"""Smoke test for the Claude-specific new-chapter examples. A local stand-in for the Messages API
answers with a tool call first (when tools are offered) and then a final reply, so every code path
runs without an API key. Its replies are never used as book output."""
import json
import os
import subprocess
import sys
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
FIRST_ARGS = {"get_order_status": {"order_id": "A1001"}, "list_notes": {}, "search_books": {"topic": "programming"}}
TICKET = {"customer_name": "stub", "product": "stub", "problem_summary": "stub", "urgency": "high",
          "follow_up_actions": ["stub"]}


class StandIn(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers["content-length"])))
        self.server.requests.append(body)
        msgs, tools = body["messages"], body.get("tools", [])
        answered = any(isinstance(m["content"], list) and any(b.get("type") == "tool_result" for b in m["content"])
                       for m in msgs)
        tool = next((t for t in tools if t.get("name") in FIRST_ARGS), None)
        if tool and not answered:
            content = [{"type": "tool_use", "id": "toolu_1", "name": tool["name"], "input": FIRST_ARGS[tool["name"]]}]
            stop = "tool_use"
        else:
            fmt = body.get("output_config", {}).get("format")
            content = [{"type": "text", "text": json.dumps(TICKET) if fmt else "stub final reply"}]
            stop = "end_turn"
        reply = {"id": "msg_1", "type": "message", "role": "assistant", "model": body["model"], "content": content,
                 "stop_reason": stop, "stop_sequence": None, "usage": {"input_tokens": 1, "output_tokens": 1}}
        data = json.dumps(reply).encode()
        self.send_response(200)
        self.send_header("content-type", "application/json")
        self.send_header("content-length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)


@pytest.fixture(scope="module")
def api():
    server = HTTPServer(("127.0.0.1", 0), StandIn)
    server.requests = []
    threading.Thread(target=server.serve_forever, daemon=True).start()
    yield server
    server.shutdown()


@pytest.mark.parametrize("script", ["StructuredOutputs.py", "ToolCalling.py", "AgentWithTools.py", "MCPAgent.py"])
def test_new_chapter_example(script, api, tmp_path):
    api.requests.clear()
    env = {**os.environ, "ANTHROPIC_BASE_URL": f"http://127.0.0.1:{api.server_port}", "ANTHROPIC_API_KEY": "stand-in",
           "NO_PROXY": "127.0.0.1,localhost", "no_proxy": "127.0.0.1,localhost", "LLM_PROVIDER": "claude"}
    run = subprocess.run([sys.executable, str(ROOT / "NewChapters" / script)], cwd=tmp_path, env=env,
                         capture_output=True, text=True, timeout=120)
    assert run.returncode == 0, run.stderr[-2000:]
    assert api.requests, "no request reached the API"
    if script != "StructuredOutputs.py":
        assert len(api.requests) >= 2, "the tool result was never sent back"
        assert all(t.get("name") for t in api.requests[0]["tools"])


def test_mcp_server_tools_work():
    sys.path.insert(0, str(ROOT / "NewChapters"))
    import library_mcp_server as lib

    assert [b["title"] for b in lib.search_books("history")] == ["Sapiens"]
    assert lib.reserve_book("Cosmos") == "Reserved 'Cosmos'."
    assert lib.reserve_book("Cosmos") == "'Cosmos' is checked out."
