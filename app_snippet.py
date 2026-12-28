# Paste this at the bottom of studybuddy/chains.py
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableLambda

from studybuddy.llm import get_llm

STUFF_LIMIT = 8000  # characters


def _summariser():
    prompt = ChatPromptTemplate.from_template(
        "Summarise for a beginner in 5 bullets:\n\n{text}"
    )
    return prompt | get_llm() | StrOutputParser()


def stuff_summary(docs):
    """One call with all the text. Use for short text."""
    text = "\n\n".join(d.page_content for d in docs)
    return _summariser().invoke({"text": text})


def map_reduce_summary(docs):
    """Summarise each part, then summarise the summaries."""
    chain = _summariser()
    parts = chain.batch(
        [{"text": d.page_content} for d in docs],
        config={"max_concurrency": 1},  # gentler on free-tier limits
    )
    return chain.invoke({"text": "\n\n".join(parts)})


def _auto_summary(docs):
    if not docs:
        return "No text found. Add a PDF or .txt file to data/."
    size = sum(len(d.page_content) for d in docs)
    return stuff_summary(docs) if size <= STUFF_LIMIT else map_reduce_summary(docs)


summarise_chain = RunnableLambda(_auto_summary)