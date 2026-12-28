"""Question answering from a context you supply."""
from cep import ask

CONTEXT = (
    "The Great Barrier Reef lies off the coast of Queensland, Australia. It is the world's largest coral "
    "reef system, made of over 2,900 individual reefs, and stretches for over 2,300 kilometres. "
    "It was named a World Heritage Site in 1981."
)


def answer(context: str, question: str) -> str:
    return ask(
        f"<context>\n{context}\n</context>\n\nAnswer the question using only the context. "
        f"If the context does not say, reply 'The context does not say.'\nQuestion: {question}"
    )


if __name__ == "__main__":
    for q in ["How long is the Great Barrier Reef?", "When was it named a World Heritage Site?",
              "How many fish species live there?"]:
        print(f"Q: {q}\nA: {answer(CONTEXT, q)}\n")
