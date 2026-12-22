from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

QUESTION = "What is an AI agent?"
SYSTEM_MESSAGES = {
    "Teacher": "You are a teacher. Explain simply, with one example, in under 80 words.",
    "Engineer": "You are a senior AI engineer. Be technical and precise, in under 80 words.",
    "Storyteller": "You are a storyteller. Answer as a tiny story, in under 80 words.",
}

for temperature in (0, 1):
    llm = ChatGoogleGenerativeAI(
        model="gemma-4-31b-it",
        temperature=temperature,
        max_tokens=2000,
    )
    for name, system_text in SYSTEM_MESSAGES.items():
        reply = llm.invoke(
            [SystemMessage(content=system_text), HumanMessage(content=QUESTION)]
        )
        print(f"\n--- {name} | temperature {temperature} ---")
        print(reply.text)