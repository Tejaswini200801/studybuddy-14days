import sys
from itertools import combinations
from pathlib import Path

import numpy as np
from langchain_text_splitters import RecursiveCharacterTextSplitter
from pypdf import PdfReader
from sentence_transformers import SentenceTransformer


def load_text(path: str) -> str:
    if path.lower().endswith(".pdf"):
        return "\n\n".join(page.extract_text() or "" for page in PdfReader(path).pages)
    return Path(path).read_text(encoding="utf-8")


def compare_chunk_sizes(text: str) -> None:
    print(f"Document length: {len(text)} characters")
    # (chunk_size, overlap): overlap kept at 20%, measured in characters
    for size, overlap in [(300, 60), (1000, 200), (2000, 400)]:
        splitter = RecursiveCharacterTextSplitter(chunk_size=size, chunk_overlap=overlap)
        chunks = splitter.split_text(text)
        print(f"\n=== size={size} overlap={overlap} ===")
        if not chunks:
            print("No text found (is this a scanned PDF?)")
            continue
        average = sum(len(c) for c in chunks) / len(chunks)
        print(f"Chunks: {len(chunks)} | average length: {average:.0f}")
        for i, chunk in enumerate(chunks[:2], 1):
            print(f"--- chunk {i} ---\n{chunk[:300]}")


# Topic: AI agents. Change these to match your own documents.
SENTENCES = {
    "T1": "AI agents use language models to plan and carry out tasks.",
    "T2": "An agent can call tools such as search to answer a question.",
    "T3": "Memory lets a chatbot remember earlier parts of a conversation.",
    "U1": "Hyderabadi biryani is cooked with rice, spices and meat.",
    "U2": "The cricket match was delayed because of heavy rain.",
    "U3": "Sunflowers turn towards the sun while they are growing.",
}


def compare_sentences() -> None:
    model = SentenceTransformer("all-MiniLM-L6-v2")
    # Normalised vectors have length 1, so dot product = cosine similarity
    vectors = model.encode(list(SENTENCES.values()), normalize_embeddings=True)
    print(f"\nEmbedding shape: {vectors.shape}")

    groups = {"on-topic pairs": [], "mixed pairs": [], "unrelated pairs": []}
    keys = list(SENTENCES)
    for i, j in combinations(range(len(keys)), 2):
        a, b = keys[i], keys[j]
        score = float(np.dot(vectors[i], vectors[j]))
        if a[0] != b[0]:
            name = "mixed pairs"
        elif a[0] == "T":
            name = "on-topic pairs"
        else:
            name = "unrelated pairs"
        groups[name].append((score, a, b))

    for name, rows in groups.items():
        print(f"\n{name} (average {np.mean([r[0] for r in rows]):.3f})")
        for score, a, b in sorted(rows, reverse=True):
            print(f"  {a}-{b}: {score:.3f}")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        compare_chunk_sizes(load_text(sys.argv[1]))
    else:
        print("No document given, skipping the chunking step.")
    compare_sentences()