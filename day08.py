# Run from the repo root: python day08.py
# Needs data/my_notes.pdf and data/my_notes.txt
import time
from pathlib import Path

from langchain_community.document_loaders import PyPDFLoader, TextLoader, WebBaseLoader

from studybuddy.chains import STUFF_LIMIT, map_reduce_summary, stuff_summary

pdf = PyPDFLoader("data/my_notes.pdf").load()
web = WebBaseLoader("https://en.wikipedia.org/wiki/Large_language_model").load()
txt = TextLoader("data/my_notes.txt", encoding="utf-8").load()

for name, docs in [("PDF", pdf), ("Web", web), ("Text", txt)]:
    print(name, "documents:", len(docs))
    for d in docs:
        print("  ", d.metadata)

# Only the start of the web page, so it fits in one prompt
web_short = [web[0].model_copy(update={"page_content": web[0].page_content[:STUFF_LIMIT]})]


def timed(fn, docs):
    start = time.perf_counter()
    result = fn(docs)
    return result, time.perf_counter() - start


s, s_time = timed(stuff_summary, web_short)
m, m_time = timed(map_reduce_summary, [p for p in pdf if p.page_content.strip()])

Path("daily").mkdir(exist_ok=True)
Path("daily/day08.md").write_text(
    f"""# Day 8: Stuff vs map-reduce

## Web page, stuff ({s_time:.1f}s, first {STUFF_LIMIT} characters)
{s}

## PDF, map-reduce ({m_time:.1f}s, {len(pdf)} pages)
{m}

## Comparison
- Faster: {"stuff" if s_time < m_time else "map-reduce"}
- More complete: TODO (check each summary against its source)
- Note: the two sources differ, so this is not a like-for-like test.
""",
    encoding="utf-8",
)
print("Saved daily/day08.md")