"""A tiny MCP server that exposes a library catalogue as tools.

Any MCP client can use it: Claude Desktop, Claude Code, or MCPAgent.py in this folder.
Run it directly with:  python library_mcp_server.py   (it talks over stdin/stdout)
"""
from mcp.server.mcpserver import MCPServer

CATALOGUE = [
    {"title": "Clean Code", "author": "Robert C. Martin", "topic": "programming", "available": True},
    {"title": "The Pragmatic Programmer", "author": "Hunt and Thomas", "topic": "programming", "available": False},
    {"title": "Sapiens", "author": "Yuval Noah Harari", "topic": "history", "available": True},
    {"title": "Cosmos", "author": "Carl Sagan", "topic": "science", "available": True},
]

server = MCPServer(name="library-catalogue")


@server.tool()
def search_books(topic: str) -> list[dict]:
    """Find books in the catalogue about a topic (programming, history or science)."""
    return [b for b in CATALOGUE if b["topic"] == topic.lower()]


@server.tool()
def reserve_book(title: str) -> str:
    """Reserve a book by its exact title if it is available."""
    for b in CATALOGUE:
        if b["title"].lower() == title.lower():
            if not b["available"]:
                return f"'{b['title']}' is checked out."
            b["available"] = False
            return f"Reserved '{b['title']}'."
    return "No book with that title."


if __name__ == "__main__":
    server.run("stdio")
