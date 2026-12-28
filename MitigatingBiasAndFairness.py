"""Mitigating bias: compare a plain prompt with one that asks for inclusive, unbiased wording."""
from cep import ask

TASK = "Write a short job description (under 120 words) for a senior software engineer."
FAIR = (
    " Use gender-neutral, inclusive language. Avoid age-coded words such as 'young' or 'digital native'. "
    "List only skills that the job really needs, and add one sentence welcoming applicants from all backgrounds."
)

if __name__ == "__main__":
    print("--- plain prompt\n" + ask(TASK))
    print("\n--- fairness-aware prompt\n" + ask(TASK + FAIR))
