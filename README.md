## Day 11: RAG Chatbot with Sources
A chatbot that answers questions from my notes and shows the file and page it used. If it finds no valid citation, it says "I don't know".

### How it works
1. **Retrieve:** find the 4 closest chunks in the Chroma index
2. **Augment:** add them, numbered, to the prompt
3. **Generate:** answer only from those chunks, with citations

### Tech stack
Python, LangChain, Groq (`openai/gpt-oss-20b`), Chroma, HuggingFace `all-MiniLM-L6-v2`

### Setup
```bash
pip install langchain-groq langchain-chroma langchain-huggingface langchain-text-splitters sentence-transformers pypdf python-dotenv
```

1. Create a `.env` file containing `GROQ_API_KEY=your_key`
2. Put your notes PDF in a `data` folder
3. Run `python rag.py`

### Test
The script asks five SQL questions and two unrelated ones (cricket, biryani), then lets you ask your own. The unrelated ones should get "I don't know".

### Files
- `rag.py`: the RAG chain (`rag_chain`)
- `retrievers.py`: PDF loading, chunking and the vector store (from Day 10)