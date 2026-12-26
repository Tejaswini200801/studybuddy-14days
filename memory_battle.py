from typing import Optional

from dotenv import load_dotenv
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from langchain_groq import ChatGroq
from pydantic import BaseModel, Field

load_dotenv()

llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0)


class Facts(BaseModel):
    name: Optional[str] = Field(None, description="User's name, only if stated")
    exam_date: Optional[str] = Field(None, description="Exam date, only if stated")


extractor = llm.with_structured_output(Facts, method="json_schema", include_raw=True)

PERSONA = (
    "You are Buddy, an exam coach. Reply in under 40 words. "
    "Do not repeat the user's name or exam date unless asked. Never guess."
)

SCRIPT = [
    "Hi, I'm Tejaswini and my exam is on 15 January.",
    "Give me one study tip.",
    "How do I stay focused?",
    "How long should my breaks be?",
    "Should I study at night?",
    "What's my name and exam date?",
]


def tokens(message):
    return (message.usage_metadata or {}).get("total_tokens", 0)


def run(trim, notebook):
    history, notes, used = [], {}, 0
    for text in SCRIPT:
        if notebook:
            result = extractor.invoke(
               SystemMessage(content="Extract the user's name and exam date from the message. "
                      "Do not answer the message. Use null if not stated.") 
            )
            used += tokens(result["raw"])  # the notebook is not free, so count it
            if result["parsed"]:
                notes.update({k: v for k, v in result["parsed"].model_dump().items() if v})

        system = PERSONA + (f" Saved facts about the user: {notes}" if notes else "")
        past = history[-4:] if trim else history
        reply = llm.invoke([SystemMessage(content=system)] + past + [HumanMessage(content=text)])
        used += tokens(reply)
        history += [HumanMessage(content=text), AIMessage(content=reply.content)]

    answer = reply.content.lower()
    remembered = all(word in answer for word in ("tejaswini", "15", "jan"))
    return remembered, used, reply.content


if __name__ == "__main__":
    modes = [
        ("Full history", False, False),
        ("Last 4 messages", True, False),
        ("Last 4 + notebook", True, True),
    ]
    rows = []
    for label, trim, notebook in modes:
        print(f"Running: {label}...")
        remembered, used, final = run(trim, notebook)
        print(f"  Final answer: {final}\n")
        rows.append((label, "Yes" if remembered else "No", used))

    print(f"{'Memory style':<20}{'Remembers?':<12}Total tokens")
    for label, remembered, used in rows:
        print(f"{label:<20}{remembered:<12}{used}")