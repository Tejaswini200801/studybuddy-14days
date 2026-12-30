# Day 10: Vector Stores and Retrievers

Part of the **#14DaysOfAIAgents** challenge (Indian Data Club / Codebasics).

## What this does

- Reads PDFs from `data/` and splits them into chunks (size 800, overlap 120)
- Embeds the chunks with `all-MiniLM-L6-v2`
- Stores them in Chroma with a `persist_directory`, so they are embedded only once
- Asks five questions and prints the source and page of each result
- Compares `k=2` with `k=6`, and similarity search with MMR

## How to run

```bash
pip install pypdf langchain-core langchain-text-splitters langchain-chroma langchain-huggingface sentence-transformers
```

Add a text-based PDF to a `data/` folder, then run:

```bash
python retrievers.py
```

To rebuild the index after changing the PDF or chunk settings, delete `chroma_db/`.

## Results

Tested on an SQL interview notes PDF by Vinay Kumar Panika (105 chunks). The PDF is not included in this repo.

For "What is the difference between DELETE and TRUNCATE?":

| Setting | Observation |
|---|---|
| Similarity, k=2 | Pages 42 and 10, both on topic |
| Similarity, k=6 | Also found page 47, plus some loosely related chunks |
| MMR, k=2 | Replaced page 10 with page 38 (ACID properties), which is less relevant |
| MMR, k=6 | More varied, but missed page 47 |

## What I learned

- Saving the index avoids re-embedding on every run
- A higher `k` gives more coverage but can add noise
- MMR adds variety, which does not always mean better results