"""Summarize long text with a map-reduce pattern: summarize each chunk, then combine the summaries."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # lets this folder import the shared cep helper

from cep import ask


def split_text(text: str, chunk_chars: int = 8000) -> list[str]:
    paragraphs, chunks, current = text.split("\n\n"), [], ""
    for p in paragraphs:
        if current and len(current) + len(p) > chunk_chars:
            chunks.append(current)
            current = ""
        current += p + "\n\n"
    return chunks + ([current] if current.strip() else [])


def query_agent(text: str) -> str:
    chunks = split_text(text)
    if len(chunks) == 1:
        return ask(f"Summarize this text in five bullet points:\n\n{text}")
    partials = [ask(f"Summarize this part of a document in three bullet points:\n\n{c}") for c in chunks]
    return ask("Combine these partial summaries into one summary of five bullet points:\n\n" + "\n\n".join(partials))


if __name__ == "__main__":
    file = sys.argv[1] if len(sys.argv) > 1 else Path(__file__).with_name("Arkansas.txt")
    print(query_agent(Path(file).read_text(encoding="utf-8")))
