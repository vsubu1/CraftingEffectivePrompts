"""Error handling: validate inputs before calling the model, and catch API errors."""
from cep import ask


def get_answer(context: str, question: str) -> str:
    if not question.strip():
        raise ValueError("Question cannot be empty.")
    if not context.strip():
        raise ValueError("Context cannot be empty.")
    return ask(f"Given the following context:\n{context}\n\nAnswer this question: {question}")


if __name__ == "__main__":
    cases = [
        ("", "What is photosynthesis?"),
        ("Plants make food from sunlight.", ""),
        ("Plants make food from sunlight, water and carbon dioxide.", "What is photosynthesis?"),
    ]
    for context, question in cases:
        try:
            print("Answer:", get_answer(context, question))
        except ValueError as e:
            print("Error:", e)
        except Exception as e:  # network or API problems
            print("API error:", type(e).__name__, e)
