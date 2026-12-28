"""Connect Claude to an MCP server: list the server's tools and let the model use them."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # lets this folder import the shared cep helper

import anyio
import anthropic
from anthropic.lib.tools.mcp import async_mcp_tool
from mcp import ClientSession
from mcp.client.stdio import StdioServerParameters, stdio_client

from cep.llm import CLAUDE_MODEL

SERVER = StdioServerParameters(command=sys.executable, args=[str(Path(__file__).with_name("library_mcp_server.py"))])


async def main():
    client = anthropic.AsyncAnthropic()
    async with stdio_client(SERVER) as (read, write):
        async with ClientSession(read, write) as mcp:
            await mcp.initialize()
            tools = (await mcp.list_tools()).tools
            print("Tools from the MCP server:", [t.name for t in tools])
            runner = client.beta.messages.tool_runner(
                model=CLAUDE_MODEL,
                max_tokens=8000,
                output_config={"effort": "low"},
                tools=[async_mcp_tool(t, mcp) for t in tools],
                messages=[{"role": "user", "content": "Find me an available programming book and reserve it."}],
            )
            async for message in runner:
                for block in message.content:
                    if block.type == "tool_use":
                        print(f"  called {block.name}({block.input})")
                    elif block.type == "text" and message.stop_reason == "end_turn":
                        print("\nAssistant:", block.text)


if __name__ == "__main__":
    anyio.run(main)
