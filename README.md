@'
# Day 5: Structured Output (Flashcards and Quiz)

Part of the #14DaysOfAIAgents challenge by Indian Data Club and Codebasics.

A terminal app that generates five flashcards and a three-question scored quiz on any topic.

## What I learned
- Free text is hard for code to parse reliably
- Pydantic models define fixed fields and types
- `with_structured_output()` returns Python objects
- Validation checks structure, not factual accuracy

## Tech
Python, LangChain, Groq (`openai/gpt-oss-20b`), Pydantic

## Run
1. `pip install -r requirements.txt`
2. Create a `.env` file containing `GROQ_API_KEY=your_key_here`
3. `python structured.py`

## Observations
- The first quiz request failed JSON validation and the retry succeeded
- Some generated answers used outdated Pydantic methods (`.json()`, `.schema()`); Pydantic v2 uses `model_dump_json()` and `model_json_schema()`
'@ | Set-Content README.md -Encoding UTF8