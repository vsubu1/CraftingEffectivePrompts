"""Structured outputs: get a reply that is guaranteed to match a typed schema (Claude, Pydantic)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # lets this folder import the shared cep helper

from typing import List

import anthropic
from pydantic import BaseModel

from cep.llm import CLAUDE_MODEL


class Ticket(BaseModel):
    customer_name: str
    product: str
    problem_summary: str
    urgency: str  # low, medium or high
    follow_up_actions: List[str]


EMAIL = """Hi, this is Priya Nair. My SmartBrew 300 coffee maker stopped heating this morning,
two days before I host a family event for 20 people. I've tried unplugging it. Can someone help fast?"""

if __name__ == "__main__":
    client = anthropic.Anthropic()
    response = client.messages.parse(
        model=CLAUDE_MODEL,
        max_tokens=4000,
        output_config={"effort": "low"},
        messages=[{"role": "user", "content": f"Turn this support email into a ticket. Urgency is low, medium or high.\n\n{EMAIL}"}],
        output_format=Ticket,
    )
    if response.stop_reason != "end_turn":
        raise SystemExit(f"No usable output: {response.stop_reason}")
    ticket = response.parsed_output
    print(ticket.model_dump_json(indent=2))
    print("\nTyped access works too:", ticket.customer_name, "/", ticket.urgency)
