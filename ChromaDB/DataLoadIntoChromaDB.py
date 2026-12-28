"""Load Sample.txt into a persistent ChromaDB collection (one chunk per line)."""
from pathlib import Path

import chromadb

HERE = Path(__file__).parent
CHROMA_DATA_PATH = str(HERE / "chroma_data")
COLLECTION_NAME = "demo_docs"


def load() -> chromadb.Collection:
    client = chromadb.PersistentClient(path=CHROMA_DATA_PATH)
    collection = client.get_or_create_collection(COLLECTION_NAME)  # default embedding model: all-MiniLM-L6-v2
    chunks = [line.strip() for line in (HERE / "Sample.txt").read_text().splitlines() if line.strip()]
    collection.upsert(ids=[f"chunk-{i}" for i in range(len(chunks))], documents=chunks)
    return collection


if __name__ == "__main__":
    col = load()
    print(f"Loaded {col.count()} chunks into '{COLLECTION_NAME}'.")
    first = col.get(ids=["chunk-0"], include=["documents", "embeddings"])
    vec = first["embeddings"][0]
    print(f"Example: '{first['documents'][0]}' -> vector of {len(vec)} numbers, starting {[round(float(v), 4) for v in vec[:5]]}")
