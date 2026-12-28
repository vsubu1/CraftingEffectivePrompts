"""Similarity search in ChromaDB: find the stored chunks closest in meaning to a question."""
from DataLoadIntoChromaDB import load

if __name__ == "__main__":
    collection = load()
    for question in ["What animals are present?", "What flowers are present?"]:
        hits = collection.query(query_texts=[question], n_results=3)
        print(f"\n{question}")
        for doc, dist in zip(hits["documents"][0], hits["distances"][0]):
            print(f"  {doc:<12} distance {dist:.3f}")
