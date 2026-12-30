"""Day 10: vector stores and retrievers. Put your PDFs in ./data, then run this file."""
from pathlib import Path

from pypdf import PdfReader
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

DATA_DIR = Path("data")
DB_DIR = "chroma_db"

# Change these to suit your PDF
QUESTIONS = [
    "What is the difference between DELETE and TRUNCATE?",
    "What are the types of joins?",
    "How do I find the second highest salary?",
    "What are the ACID properties?",
    "How can I improve query performance?",
]


def load_chunks():
    pages = []
    for pdf in sorted(DATA_DIR.glob("*.pdf")):
        for number, page in enumerate(PdfReader(pdf).pages, start=1):
            text = page.extract_text() or ""
            if text.strip():
                pages.append(Document(page_content=text,
                                      metadata={"source": pdf.name, "page": number}))
    if not pages:
        raise SystemExit("No readable text found. Add a text-based PDF to ./data")
    splitter = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=120)
    return splitter.split_documents(pages)


def get_store():
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    store = Chroma(collection_name="studybuddy",
                   embedding_function=embeddings,
                   persist_directory=DB_DIR,
                   collection_metadata={"hnsw:space": "cosine"})
    count = len(store.get()["ids"])
    if count:
        print(f"Loaded saved index: {count} chunks (nothing re-embedded)")
    else:
        chunks = load_chunks()
        store.add_documents(chunks)
        print(f"Built new index: {len(chunks)} chunks saved to {DB_DIR}/")
    return store


def show(store, question, search_type, k):
    kwargs = {"k": k}
    if search_type == "mmr":
        kwargs.update(fetch_k=20, lambda_mult=0.5)
    retriever = store.as_retriever(search_type=search_type, search_kwargs=kwargs)
    print(f"\n  [{search_type}, k={k}]")
    for i, doc in enumerate(retriever.invoke(question), start=1):
        preview = " ".join(doc.page_content.split())[:90]
        print(f"   {i}. {doc.metadata['source']} p.{doc.metadata['page']} | {preview}")


if __name__ == "__main__":
    store = get_store()
    for question in QUESTIONS:
        print("\n" + "=" * 80 + f"\nQ: {question}")
        for search_type in ("similarity", "mmr"):
            for k in (2, 6):
                show(store, question, search_type, k)