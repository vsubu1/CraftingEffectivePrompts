"""A small agent: give the model tools and a goal, and let the SDK's tool runner drive the loop."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # lets this folder import the shared cep helper

import anthropic
from anthropic import beta_tool

from cep.llm import CLAUDE_MODEL

NOTES = {
    "visitors.txt": "Teen visitors per month in 2027: Jan 120, Feb 135, Mar 160, Apr 158, May 190, Jun 240.",
    "events.txt": "Coding club started in May. Manga corner opened in March. Exam study nights began in June.",
    "budget.txt": "Remaining 2027 programme budget: 3,000 dollars. A coding club session costs 150 dollars.",
}
REPORT = {}


@beta_tool
def list_notes() -> str:
    """List the names of the library's note files."""
    return ", ".join(NOTES)


@beta_tool
def read_note(name: str) -> str:
    """Read one note file.

    Args:
        name: The file name, for example visitors.txt.
    """
    return NOTES.get(name, "No such note.")


@beta_tool
def save_report(title: str, body: str) -> str:
    """Save the finished report.

    Args:
        title: A short title.
        body: The report text.
    """
    REPORT.update(title=title, body=body)
    return "Saved."


if __name__ == "__main__":
    client = anthropic.Anthropic()
    runner = client.beta.messages.tool_runner(
        model=CLAUDE_MODEL,
        max_tokens=8000,
        output_config={"effort": "medium"},
        tools=[list_notes, read_note, save_report],
        messages=[{"role": "user", "content": (
            "Read the library notes, then save a report of under 150 words that explains what drove teen "
            "visits up in 2027 and how many more coding club sessions the budget allows.")}],
    )
    for message in runner:
        for block in message.content:
            if block.type == "tool_use":
                print(f"agent called {block.name}({block.input})")
    print(f"\n{REPORT.get('title', '(no report saved)')}\n{REPORT.get('body', '')}")
