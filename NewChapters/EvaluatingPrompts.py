"""Evaluating prompts: score two prompt versions against the same labelled test set."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # lets this folder import the shared cep helper

from cep import ask

TEST_SET = [
    ("I waited 40 minutes and nobody answered my call.", "negative"),
    ("Delivery was a day early, nice surprise!", "positive"),
    ("The package contains two cables and a manual.", "neutral"),
    ("Not bad at all, though the app could be faster.", "mixed"),
    ("Absolutely love the new update.", "positive"),
    ("It broke, they replaced it the same day, but now the replacement rattles.", "mixed"),
    ("Your store opens at 9 on weekdays.", "neutral"),
    ("Worst checkout experience I've had this year.", "negative"),
]

PROMPT_A = "What is the sentiment of this text?\n\n{text}"
PROMPT_B = (
    "Classify the sentiment of the text as exactly one word: positive, negative, neutral or mixed. "
    "Use 'mixed' when the text has both positive and negative parts, and 'neutral' for plain facts. "
    "Reply with the one word only.\n\nText: {text}"
)


def score(template: str) -> tuple[float, list]:
    rows = []
    for text, expected in TEST_SET:
        got = ask(template.format(text=text), effort="low", max_tokens=300).strip().lower().rstrip(".")
        rows.append((text, expected, got, got == expected))
    return sum(r[3] for r in rows) / len(rows), rows


if __name__ == "__main__":
    for name, template in [("Prompt A (vague)", PROMPT_A), ("Prompt B (explicit)", PROMPT_B)]:
        accuracy, rows = score(template)
        print(f"\n{name}: exact-match accuracy {accuracy:.0%}")
        for text, expected, got, ok in rows:
            print(f"  {'PASS' if ok else 'FAIL'}  expected={expected:<8} got={got[:40]!r}")
