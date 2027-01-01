# Day 12: Introduction to n8n

## What I built
Manual Trigger -> HTTP Request -> Edit Fields -> Basic LLM Chain (Groq).
It fetches a Wikipedia summary and turns it into 3 StudyBuddy bullet points.

## Concepts
- **Trigger:** the event that starts a workflow. I used a manual click.
- **Node:** one step that takes input, does a job and passes output on.
- **JSON items:** nodes pass a list of records to each other, each holding its data under `json`.
- **Expressions:** `{{ $json.title }}` pulls a value from the incoming item.
- **Credentials:** API keys are stored in n8n, not typed into nodes.

![Workflow run](day12.png)