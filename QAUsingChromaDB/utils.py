"""Retrieval-augmented generation (RAG): retrieve relevant chunks from ChromaDB, then answer from them."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # lets this folder import the shared cep helper

import chromadb

from cep import ask


def chunk(text: str, size: int = 400, overlap: int = 50) -> list[str]:
    return [text[i : i + size] for i in range(0, len(text), size - overlap)]


def query_agent(document: str, question: str, k: int = 3) -> tuple[str, list[str]]:
    collection = chromadb.EphemeralClient().get_or_create_collection("doc")
    pieces = chunk(document)
    collection.upsert(ids=[str(i) for i in range(len(pieces))], documents=pieces)
    found = collection.query(query_texts=[question], n_results=min(k, len(pieces)))["documents"][0]
    context = "\n---\n".join(found)
    answer = ask(
        f"<context>\n{context}\n</context>\n\nAnswer the question using only the context. "
        f"If it is not there, say so.\nQuestion: {question}"
    )
    return answer, found


if __name__ == "__main__":
    doc = Path(__file__).with_name("Arkansas.txt").read_text(encoding="utf-8")
    question = sys.argv[1] if len(sys.argv) > 1 else "Which river forms the eastern border of Arkansas?"
    answer, found = query_agent(doc, question)
    print("Question:", question)
    print("\nRetrieved chunks:")
    for c in found:
        print(" -", c.replace("\n", " ")[:120], "...")
    print("\nAnswer:", answer)
