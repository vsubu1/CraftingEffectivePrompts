"""Length control: set the length in the prompt, and cap it with max_tokens as a safety net."""
from cep import ask


def explain(topic: str, length: str) -> str:
    return ask(f"Explain the concept of {topic} in {length}.", max_tokens=1000)


if __name__ == "__main__":
    topic = "happiness"
    print("--- one sentence\n" + explain(topic, "exactly one sentence"))
    print("\n--- about 150 words\n" + explain(topic, "about 150 words, in two paragraphs"))
