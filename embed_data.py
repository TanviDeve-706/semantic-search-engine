"""embed_data.py — embed the dataset once and cache the vectors.

Run this ONCE (or whenever the dataset changes). The search CLI then loads
the cached .npy file instead of recomputing embeddings every time.
"""
import json
import os
import numpy as np
from sentence_transformers import SentenceTransformer

MODEL_NAME = "all-MiniLM-L6-v2"   # 384-dimensional sentence embeddings

def main():
    model = SentenceTransformer(MODEL_NAME)

    with open("data/dataset.json", encoding="utf-8") as f:
        data = json.load(f)

    # Normalize text the same way you would for keyword search
    texts = [entry["text"].lower().strip() for entry in data]

    # normalize_embeddings=True makes cosine similarity = plain dot product later
    embeddings = model.encode(texts, normalize_embeddings=True)

    os.makedirs("embeddings", exist_ok=True)
    np.save("embeddings/dataset_embeddings.npy", embeddings)
    print(f"Embedded {len(texts)} entries -> shape {embeddings.shape}")

if __name__ == "__main__":
    main()