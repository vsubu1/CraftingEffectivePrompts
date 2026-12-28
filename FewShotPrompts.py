"""Few-shot prompting: show a few worked examples, then ask for a new one."""
from cep import ask

EXAMPLES = [
    ("The battery lasts all day and charges fast.", "Positive"),
    ("The screen cracked after one week.", "Negative"),
    ("It arrived on Tuesday in a brown box.", "Neutral"),
]


def few_shot_prompt(review: str) -> str:
    shots = "\n\n".join(f"Review: {text}\nLabel: {label}" for text, label in EXAMPLES)
    prompt = (
        "Label each product review as Positive, Negative or Neutral.\n\n"
        f"{shots}\n\nReview: {review}\nLabel:"
    )
    return ask(prompt, system="Reply with the label only.")


if __name__ == "__main__":
    for review in [
        "Setup took two minutes and the sound is superb.",
        "The fan is so loud I returned it.",
        "The manual is printed in four languages.",
    ]:
        print(f"Review: {review}\nLabel:  {few_shot_prompt(review)}\n")
