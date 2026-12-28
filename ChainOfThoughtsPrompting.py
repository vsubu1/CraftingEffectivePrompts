"""Chain-of-thought prompting: ask the model to work through the steps before answering."""
from cep import ask


def chain_of_thought_prompt(steps: list[str]) -> str:
    problem = " ".join(steps)
    prompt = (
        f"{problem}\n\n"
        "Work through the problem one step at a time, writing each step on its own line. "
        "Then give the final answer on a last line that starts with 'Answer:'."
    )
    return ask(prompt)


if __name__ == "__main__":
    steps = [
        "I gave John 10 chocolates.",
        "John gave 5 chocolates to his friend, David.",
        "John ate 2 chocolates. How many chocolates does John have right now?",
    ]
    print(chain_of_thought_prompt(steps))
