"""search.py — interactive CLI: semantic search vs. keyword search.

Usage:
    python search.py
Type a query, get the top-3 semantic results with similarity scores.
Type 'compare <query>' to see keyword search side by side.
Type 'exit' to quit.
"""
import json
import sys
import numpy as np
from sentence_transformers import SentenceTransformer

MODEL_NAME = "all-MiniLM-L6-v2"
TOP_K = 3

model = SentenceTransformer(MODEL_NAME)
data = json.load(open("data/dataset.json", encoding="utf-8"))
embeddings = np.load("embeddings/dataset_embeddings.npy")


def semantic_search(query, k=TOP_K):
    """Embed the live query and rank dataset entries by cosine similarity."""
    q_vec = model.encode([query.lower().strip()], normalize_embeddings=True)
    scores = (embeddings @ q_vec.T).flatten()      # cosine sim (both normalized)
    top = np.argsort(scores)[::-1][:k]
    return [(int(i), float(scores[i])) for i in top]


def keyword_search(query, k=TOP_K):
    """Naive word-overlap keyword search: score = count of query words in text."""
    words = query.lower().split()
    ranked = []
    for i, entry in enumerate(data):
        text = entry["text"].lower()
        score = sum(1 for w in words if w in text)
        ranked.append((i, score))
    ranked.sort(key=lambda x: x[1], reverse=True)
    return ranked[:k]


def show(title, results):
    print(f"  -- {title} --")
    for idx, score in results:
        if score == 0:
            print("    [no match]")
            break
        print(f"    [{score:.3f}] {data[idx]['title']}: {data[idx]['text']}")


if __name__ == "__main__":
    print("Semantic Search CLI (thriller/detective movies)")
    print("Commands: <query> | compare <query> | exit\n")
    while True:
        try:
            query = input("Query: ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if query.lower() == "exit":
            break
        if not query:
            continue
        if query.lower().startswith("compare "):
            q = query[8:]
            show("SEMANTIC", semantic_search(q))
            show("KEYWORD", keyword_search(q))
        else:
            show("SEMANTIC", semantic_search(query))
        print()