"""Informativeness: give context so the answer is specific and useful rather than generic."""
from cep import ask

TEMPLATE = "Given the following context:\n{context}\n\nExplain the concept of {question}."

if __name__ == "__main__":
    question = "compound interest"
    print("--- without context\n" + ask(f"Explain the concept of {question}.", max_tokens=800))
    context = (
        "I am 25, I just started my first job, and I can save $200 a month. "
        "Use my numbers in a worked example and keep it under 150 words."
    )
    print("\n--- with context\n" + ask(TEMPLATE.format(context=context, question=question)))
