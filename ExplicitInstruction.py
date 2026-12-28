"""Explicit instructions: compare a vague prompt with one that states audience, format and length."""
from cep import ask

VAGUE = "Tell me about exercise."
EXPLICIT = (
    "Write three bullet points on the benefits of a 20-minute daily walk for office workers over 40. "
    "Each bullet must be one sentence and name one specific health benefit."
)

if __name__ == "__main__":
    print("--- vague prompt\n" + ask(VAGUE, max_tokens=600))
    print("\n--- explicit prompt\n" + ask(EXPLICIT))
