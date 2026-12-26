"""Day 6: a terminal chatbot that remembers (until you trim its history)."""
from dotenv import load_dotenv
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from langchain_groq import ChatGroq

load_dotenv()  # reads GROQ_API_KEY from .env

llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0.3)

persona = SystemMessage(content=(
    "You are Buddy, a friendly study coach for a student preparing for an exam. "
    "Answer in 2-3 short sentences. Do not repeat the user's name or exam date "
    "unless asked. If you don't know something about the user, say so. Never guess."
))

KEEP_LAST = 4  # messages kept when trimming (4 = last 2 turns)


def main():
    history = []  # the only "memory" the bot has
    trim = False
    turn = 0
    print("Commands: /trim  /full  /history  /reset  /quit")

    while True:
        user = input("\nYou: ").strip()
        if not user:
            continue
        if user == "/quit":
            break
        if user in ("/trim", "/full"):
            trim = user == "/trim"
            print(f"Mode: {'last ' + str(KEEP_LAST) + ' messages' if trim else 'full history'}")
            continue
        if user == "/reset":
            history, turn = [], 0
            print("History cleared.")
            continue

        past = history[-KEEP_LAST:] if trim else history

        if user == "/history":
            print(f"The next call will include {len(past)} past messages:")
            for m in past:
                print(f"  {m.type}: {m.content[:80]}")
            continue

        question = HumanMessage(content=user)
        try:
            reply = llm.invoke([persona] + past + [question])
        except Exception as e:
            print(f"API error: {e}")
            continue

        turn += 1
        history += [question, AIMessage(content=reply.content)]

        usage = reply.usage_metadata or {}
        print(f"Buddy: {reply.content}")
        print(f"[turn {turn} | past messages sent: {len(past)} | "
              f"input tokens: {usage.get('input_tokens', '?')}]")


if __name__ == "__main__":
    main()