"""Day 11: RAG chatbot with sources. Put your notes PDF in ./data, then: python rag.py"""
import re

from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_groq import ChatGroq

from retrievers import get_store  # Day 10: same embeddings, same saved index

load_dotenv()
IDK = "I don't know"

retriever = get_store().as_retriever(search_kwargs={"k": 4})
model = ChatGroq(model="openai/gpt-oss-20b", temperature=0)

prompt = ChatPromptTemplate.from_messages([
    ("system",
     "Answer ONLY from the numbered notes below. After each fact, cite the note "
     "number like [1]. If the notes do not contain the answer, reply exactly: "
     "I don't know\n\nNotes:\n{context}"),
    ("human", "{question}"),
])


def format_docs(docs):
    return "\n\n".join(f"[{i}] {d.page_content}" for i, d in enumerate(docs, 1))


def add_sources(x):
    """Page numbers come from metadata, so the model cannot invent them."""
    answer = x["answer"].strip()
    if answer.replace("’", "'").lower().startswith(IDK.lower()):
        return IDK
    cited = sorted({int(n) for group in re.findall(r"[\[【]([\d,\s]+)", answer)
                    for n in re.findall(r"\d+", group)})
    lines = [f"  [{n}] {x['docs'][n - 1].metadata['source']}, "
             f"page {x['docs'][n - 1].metadata['page']}"
             for n in cited if 1 <= n <= len(x["docs"])]
    if not lines:  # no valid citation means we don't trust the answer
        return IDK
    return answer + "\n\nSources:\n" + "\n".join(lines)


rag_chain = (
    RunnablePassthrough.assign(docs=lambda x: retriever.invoke(x["question"]))  # Retrieve
    | RunnablePassthrough.assign(context=lambda x: format_docs(x["docs"]))      # Augment
    | RunnablePassthrough.assign(answer=prompt | model | StrOutputParser())     # Generate
    | add_sources
)

TESTS = [
    # five your notes answer
    "What is the difference between DELETE and TRUNCATE?",
    "What are the types of joins?",
    "How do I find the second highest salary?",
    "What are the ACID properties?",
    "How can I improve query performance?",
    # two they do not
    "Who won the 2011 Cricket World Cup?",
    "How do I make Hyderabadi biryani?",
]

if __name__ == "__main__":
    for q in TESTS:
        print("\n" + "=" * 70 + f"\nQ: {q}\n{rag_chain.invoke({'question': q})}")
    while q := input("\nAsk (Enter to quit): ").strip():
        print(rag_chain.invoke({"question": q}))