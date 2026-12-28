"""Exploratory prompts: open questions that invite the model to explore ideas and angles."""
import sys

from cep import ask

if __name__ == "__main__":
    question = sys.argv[1] if len(sys.argv) > 1 else (
        "What might cities look like in 2050 if most people worked from home? "
        "Explore three different possibilities, with one surprising consequence for each."
    )
    print("Question:", question, "\n")
    print(ask(question))
