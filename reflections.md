# Reflections

## What is an embedding?

An embedding is a numerical vector (a list of floats, e.g. 384 numbers from
all-MiniLM-L6-v2) that represents the *meaning* of a piece of text. Sentences
that mean similar things are placed close together in this 384-dimensional
vector space, even if they share no words at all. Cosine similarity measures
the angle between two vectors: small angle = similar meaning, regardless of
how long the vectors are. So a search becomes a geometry problem — find the
dataset vectors closest to the query vector — instead of a word-matching problem.

## One concrete query where semantic search beat keyword search

Query: "mind games that make someone question their own reality"

Keyword search returned scores of 0 for every movie — none of the words
"mind", "games", "question", or "reality" literally appear in the relevant
entries. Semantic search, however, ranked **The Game** (a game engineered to
destroy a man's sense of reality) and **Shutter Island** (an investigator who
turns out to be the patient) as its top results.

Why? The embedding model was trained so that paraphrases and semantically
related phrases land near each other. "Question their own reality" sits close
to "uncovers a disturbing truth about himself" in vector space even though the
words are completely different. Keyword search has no mechanism for this — it
only counts shared characters.

## Limits of the in-memory approach, and how a vector DB helps

1. **Memory:** 384 floats (float32) per document = ~1.5 KB per entry. At a million
documents that's ~1.5 GB just to hold the vectors in RAM — and RAM is the
*only* storage, so everything is lost when the process ends.
2. **Speed:** Every query scans the entire matrix once (O(n)). A brute-force
similarity search over a few hundred entries is instant; over a few million
it takes seconds per query, which is unusable for a real product.
3. **No persistence or updates:** The .npy cache must be rebuilt from scratch for
any dataset change; there's no incremental insert/update/delete.

A vector database like **ChromaDB** helps by:

- **Persistence:** embeddings live on disk and survive restarts.
- **Approximate nearest neighbor (ANN) indexes** (e.g. HNSW): instead of
scanning every vector, the index prunes the search space, giving millisecond
queries even over millions of documents, at the cost of a small, tunable
accuracy trade-off.
- **Metadata filtering:** combine vector similarity with filters (e.g. "only
thriller movies from the 1990s") in one query.
- **Incremental operations:** insert, update, and delete individual documents
without rebuilding the whole index.

In short: the in-memory NumPy approach is perfect for learning (and for this
40-entry dataset), but a vector DB is the production-scale version of the same
idea — which is exactly what Week 3 wires into the chatbot.