"""Tool calling, step by step: the model asks for a tool, your code runs it, the result goes back.

This is the manual loop, so you can see every message. AgentWithTools.py shows the shorter way.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # lets this folder import the shared cep helper

import json

import anthropic

from cep.llm import CLAUDE_MODEL

ORDERS = {"A1001": {"item": "Noise-cancelling headphones", "status": "shipped", "eta": "2027-01-04"},
          "A1002": {"item": "USB-C dock", "status": "processing", "eta": "2027-01-09"}}

TOOLS = [
    {
        "name": "get_order_status",
        "description": "Look up an order by its ID and return the item, status and estimated delivery date.",
        "input_schema": {"type": "object", "properties": {"order_id": {"type": "string"}},
                         "required": ["order_id"], "additionalProperties": False},
        "strict": True,
    },
    {
        "name": "days_between",
        "description": "Count the days between two ISO dates (YYYY-MM-DD).",
        "input_schema": {"type": "object", "properties": {"start": {"type": "string"}, "end": {"type": "string"}},
                         "required": ["start", "end"], "additionalProperties": False},
        "strict": True,
    },
]


def run_tool(name: str, args: dict) -> str:
    if name == "get_order_status":
        return json.dumps(ORDERS.get(args["order_id"], {"error": "order not found"}))
    if name == "days_between":
        from datetime import date
        return str((date.fromisoformat(args["end"]) - date.fromisoformat(args["start"])).days)
    return f"unknown tool {name}"


if __name__ == "__main__":
    client = anthropic.Anthropic()
    messages = [{"role": "user", "content": "Today is 2026-12-28. Where are my orders A1001 and A1002, "
                                            "and how many days until each should arrive?"}]
    print("User:", messages[0]["content"])
    while True:
        response = client.beta.messages.create(
            model=CLAUDE_MODEL, max_tokens=4000, tools=TOOLS, messages=messages,
            output_config={"effort": "low"},
            betas=["server-side-fallback-2026-07-01"], fallbacks="default",
        )
        if response.stop_reason != "tool_use":
            break
        messages.append({"role": "assistant", "content": response.content})
        results = []
        for block in response.content:
            if block.type == "tool_use":
                output = run_tool(block.name, block.input)
                print(f"  tool call: {block.name}({json.dumps(block.input)}) -> {output}")
                results.append({"type": "tool_result", "tool_use_id": block.id, "content": output})
        messages.append({"role": "user", "content": results})  # all results in one message
    if response.stop_reason != "end_turn":
        raise SystemExit(f"Stopped early: {response.stop_reason}")
    print("\nAssistant:", "".join(b.text for b in response.content if b.type == "text"))
