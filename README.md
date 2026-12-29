## Day 9: Chunking and embeddings
- Test document: 6,001 characters
- Chunks (size/overlap): 300/60 → 25, 1000/200 → 8, 2000/400 → 4
- Model: all-MiniLM-L6-v2 (384 dimensions)
- Average cosine similarity: on-topic 0.416, mixed 0.001, unrelated 0.045
- Takeaway: sentences on the same topic scored much higher than the others.