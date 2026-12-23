import time
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama

load_dotenv()

# Swap a model by changing one line
MODELS = {
    "Groq large": ChatGroq(model="openai/gpt-oss-120b", temperature=0),
    "Groq small": ChatGroq(model="openai/gpt-oss-20b", temperature=0),
    "Ollama local": ChatOllama(model="llama3.2:3b", temperature=0),
}

# USD per 1M tokens (input, output), checked 23 Dec 2026. Local = no API fee.
PRICES = {"Groq large": (0.15, 0.60), "Groq small": (0.075, 0.30), "Ollama local": (0, 0)}

PROMPTS = [
    "Explain what an AI agent is to a 10-year-old in 3 sentences.",
    "A shirt costs 800 rupees. It gets a 25% discount, then 18% GST is added. What is the final price? Show the steps.",
    "Write a Python function that returns the second largest unique number in a list. Handle edge cases.",
    "Classify this review as Positive, Negative or Mixed, and reply with only that one word: 'The camera is great but the battery dies by noon.'",
    "All roses are flowers. Some flowers fade quickly. Can we conclude that some roses fade quickly? Answer yes or no, then explain in 2 sentences.",
]


def ask_score():
    while True:
        s = input("Score 1-5 (5 = correct, clear, follows the prompt): ").strip()
        if s in {"1", "2", "3", "4", "5"}:
            return int(s)


# Load the local model first so load time does not count against it
MODELS["Ollama local"].invoke("hi")

rows, answers = [], []
for i, prompt in enumerate(PROMPTS, 1):
    for name, llm in MODELS.items():
        start = time.perf_counter()
        reply = llm.invoke(prompt)
        seconds = time.perf_counter() - start

        usage = reply.usage_metadata or {}
        in_price, out_price = PRICES[name]
        cost = (usage.get("input_tokens", 0) * in_price
                + usage.get("output_tokens", 0) * out_price) / 1_000_000

        print(f"\n=== Prompt {i} | {name} | {seconds:.2f}s ===\n{reply.content}\n")
        rows.append((i, name, seconds, ask_score(), cost))
        answers.append(f"### Prompt {i}: {name}\n\n{reply.content}\n")

lines = ["# Results", "", "| Prompt | Model | Time (s) | Score | Cost (USD) |", "|---|---|---|---|---|"]
lines += [f"| {p} | {n} | {t:.2f} | {s} | {c:.6f} |" for p, n, t, s, c in rows]
lines += ["", "## Summary", "", "| Model | Avg time (s) | Avg score | Total cost (USD) |", "|---|---|---|---|"]
for name in MODELS:
    mine = [r for r in rows if r[1] == name]
    lines.append(f"| {name} | {sum(r[2] for r in mine)/len(mine):.2f} "
                 f"| {sum(r[3] for r in mine)/len(mine):.1f} | {sum(r[4] for r in mine):.6f} |")
lines += ["", "## Answers", ""] + answers

with open("results.md", "w", encoding="utf-8") as f:
    f.write("\n".join(lines))
print("\nSaved results.md")