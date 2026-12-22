# Day 2: Set Up and Make Your First LLM Call

In this task I set up a Python virtual environment, stored my API key
safely in a .env file, and called an LLM using LangChain.

## Concepts
- **Virtual environment:** keeps this project's packages separate.
- **.env:** holds the API key so it stays out of GitHub.
- **LangChain:** a framework that gives a common way to work with different LLMs.
- **Messages:** System sets the behaviour, Human is the question,
  AI is the model's reply.
- **Model name:** selects which LLM answers.
- **Temperature:** controls randomness. Lower is more consistent.
- **Max tokens:** limits the length of the response.

## Challenge
I asked "What is an AI agent?" with three system messages
(Teacher, Engineer, Storyteller) at temperature 0 and 1.


![Day 2 Output](day2_llm_call.png)