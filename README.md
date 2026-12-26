# 🧠 Day 6: A Chatbot That Remembers
Built with LangChain and Groq for #14DaysOfAIAgents.

## The idea
An LLM has no memory of its own. A chatbot "remembers" only because the code sends earlier messages back with every question.

## Two scripts

| | `day6_chatbot.py` | `memory_battle.py` |
|---|---|---|
| Purpose | Chat with the bot yourself | Compare memory styles |
| Input | You type messages | Fixed script, runs by itself |
| Memory | Full history or last 4 messages | Full, last 4, and last 4 + notebook |
| Switching | `/full` and `/trim` | Tests all three in one run |
| Shows | Past messages and input tokens per turn | Whether it remembers, and total tokens |

## Memory styles

| Style | How it works | Trade-off |
|---|---|---|
| Full history | Sends every past message | Token use keeps growing |
| Last 4 messages | Sends only recent messages | Forgets older details |
| Last 4 + notebook | Recent messages plus saved name and exam date | Extra call each turn to save facts |

## Run it
Add `GROQ_API_KEY` to a `.env` file, then:

```bash
pip install langchain-groq python-dotenv
python day6_chatbot.py     # chat (type /quit to exit)
python memory_battle.py    # comparison
```
