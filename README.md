# Day 3: Open and Closed Models

Part of #14DaysOfAIAgents (Indian Data Club x Codebasics).

## Open vs closed
| | Open-weight | Closed |
|---|---|---|
| Examples | gpt-oss, Llama, Qwen | GPT-5 family, Claude, Gemini |
| Download the weights | Yes | No |
| Run locally or offline | Yes, if your hardware can | No |
| Fine-tune | Yes, subject to the licence | Only if the provider offers it |
| Setup | You host it, or use a host like Groq | Provider API or app |

Open-weight does not always mean fully open source: training data and code are often not released.

## Ollama vs Groq
Ollama runs models on your machine: private, offline, no per-token fee, speed depends on your hardware.
Groq runs open-weight models in the cloud: fast, needs an API key and internet, has rate limits.

## Run
1. Install Ollama from ollama.com, then ` pull llama3.2:3b`
2. `pip install -r requirements.txt`
3. Create `.env` containing `GROQ_API_KEY=your_key`
4. `python compare.py`, score each answer, and read `results.md`

