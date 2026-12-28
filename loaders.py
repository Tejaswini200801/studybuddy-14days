from pathlib import Path

from langchain_community.document_loaders import PyPDFLoader, TextLoader


def load_all(folder="data"):
    """Load every PDF and text file in a folder into LangChain Documents."""
    docs = []
    for path in sorted(Path(folder).glob("*")):
        suffix = path.suffix.lower()
        if suffix == ".pdf":
            docs.extend(PyPDFLoader(str(path)).load())  # one per page
        elif suffix == ".txt":
            docs.extend(TextLoader(str(path), encoding="utf-8").load())
    return [d for d in docs if d.page_content.strip()]