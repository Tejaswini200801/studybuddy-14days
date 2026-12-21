# Day 01: What Is an AI Agent? (AI vs ML vs DL vs GenAI)

## 1. AI Agent vs. Chatbot
An **AI Agent** is an LLM-powered system that can reason, use tools, make decisions, and take autonomous steps to achieve a goal. While a standard **chatbot** simply replies to prompts with text, an **AI agent** actively takes action in the real world or across software tools.

## 2. AI vs. ML vs. DL vs. GenAI (In My Own Words)
These four fields sit inside each other like nested circles, with **AI Agents** sitting on top to coordinate actions:

1. **Artificial Intelligence (AI) [Outer Circle]:** The broadest field—any computer system designed to mimic human intelligence, logic, or decision-making.
   * *Examples:* Chess-playing engines (Stockfish), Rule-based smart thermostats.
2. **Machine Learning (ML) [Inside AI]:** A subset of AI where algorithms learn patterns from historical data to make predictions without being explicitly programmed for every rule.
   * *Examples:* Gmail spam filters, Netflix/Spotify recommendation systems.
3. **Deep Learning (DL) [Inside ML]:** A subset of ML that uses multi-layered artificial neural networks to learn complex patterns from large amounts of unstructured data like images and audio.
   * *Examples:* Apple Face ID unlock, Real-time speech-to-text transcription.
4. **Generative AI (GenAI) [Innermost Circle]:** A subset of DL focused on creating brand-new content—such as text, code, images, or audio—by predicting the next token or pixel.
   * *Examples:* ChatGPT / Gemini (text & code generation), Midjourney (image generation).
## 3. Experiment 1: Asking the Same Question Twice
* **Prompt used:** `"Explain how an LLM works in two sentences."`
* **Response 1:** "A Large Language Model (LLM) is trained on massive amounts of text data to recognize patterns in human language. When given a prompt, it generates a response by predicting the most probable next word (or token) one at a time."
* **Response 2:** "An LLM learns grammar, facts, and reasoning patterns by analyzing billions of sentences during training. It answers your questions by calculating probabilities to select the best sequence of words that logically follows your input."
* **Observation:** Even though the exact same prompt was used twice, both answers used different phrasing and sentence structures. This happens because LLMs are **probabilistic**—they sample the next token based on likelihood rather than pulling a static, pre-written answer from a database.
## 4. Experiment 2: Catching an LLM Hallucination
* **Local/Recent Question Asked:** `"What was the exact peak-hour traffic diversion announced yesterday near Gachibowli Flyover in Hyderabad?"`
* **What the Chatbot Claimed:** *"Yesterday, Hyderabad Traffic Police diverted all heavy vehicles from Gachibowli Flyover toward Kondapur via Botanical Garden Road between 5:00 PM and 9:00 PM due to metro pillar work."*
* **Actual Fact / Verification:** Checking the official Hyderabad Traffic Police X (Twitter) feed showed **no traffic diversion** occurred at Gachibowli Flyover yesterday.
* **Takeaway:** Because an LLM's primary goal is to generate plausible-sounding text rather than verify real-time facts, it confidently invented realistic local street names (Kondapur, Botanical Garden Road) to satisfy the prompt—a classic **hallucination**.
