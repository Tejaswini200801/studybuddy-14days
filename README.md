# Day 4: Prompt Templates and First Chain

Part of the **14 Days of AI Agents** challenge by Indian Data Club and Codebasics.

## What it does

- `explain_chain` (`prompt | model | parser`) explains a topic at school, college or professional level.
- `study_chain` creates the explanation, then adds three revision points.
- `.batch()` runs three topics at once.

## Tech stack

Python, LangChain (LCEL), Groq (`openai/gpt-oss-20b`)

## Setup

1. Install the packages:

   ```bash
   pip install -U langchain-core langchain-groq python-dotenv
   ```

2. Create a `.env` file in the project folder:

   ```
   GROQ_API_KEY=your_key_here
   ```

3. Run the script:

   ```bash
   python chains.py
   ```

## Sample output (shortened)

```
=== photosynthesis (school) ===
Plants are like tiny factories that turn sunlight into food...

Revision points:
- Chlorophyll in leaf cells captures sunlight to power the conversion of water and CO₂ into glucose and O₂.
- The reaction produces glucose for plant energy and releases oxygen as a by-product.
- Photosynthesis is the fundamental process that supplies Earth’s oxygen and sustains life.
```

## What I learned

- Prompt templates make one prompt reusable with `{topic}` and `{level}`.
- In a workflow the steps are fixed in code; an agent decides its own next step.
- Model output needs checking: one answer suggested tail-call optimization, which standard Python (CPython) does not do.