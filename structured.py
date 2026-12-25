"""Day 5: Structured output - flashcards and a scored terminal quiz."""
import os
import sys

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from pydantic import BaseModel, Field, field_validator

load_dotenv()
MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-20b")


class Flashcard(BaseModel):
    front: str = Field(description="A short question or term")
    back: str = Field(description="A clear, correct answer in 1-2 sentences")


class FlashcardSet(BaseModel):
    topic: str
    cards: list[Flashcard] = Field(min_length=5, max_length=5)


class QuizQuestion(BaseModel):
    question: str
    options: list[str] = Field(
        min_length=4, max_length=4,
        description="Four different options, without A/B/C/D labels",
    )
    correct_index: int = Field(ge=0, le=3, description="0-based index of the correct option")
    explanation: str = Field(description="Why that option is correct")

    @field_validator("options")
    @classmethod
    def options_must_differ(cls, v):
        if len({o.strip().lower() for o in v}) != len(v):
            raise ValueError("options must be different")
        return v


class Quiz(BaseModel):
    questions: list[QuizQuestion] = Field(min_length=3, max_length=3)


def generate(llm, schema, prompt, attempts=3):
    """Ask for output matching the schema; retry if it fails validation."""
    structured = llm.with_structured_output(schema, method="json_schema")
    for n in range(1, attempts + 1):
        try:
            result = structured.invoke(prompt)
            if result is not None:
                return result
            print(f"Attempt {n}: empty result")
        except Exception as e:
            print(f"Attempt {n} failed: {e}")
    sys.exit("Could not get valid output. Check your API key and model name.")


def ask_choice():
    while True:
        answer = input("Your answer (A-D): ").strip().upper()
        if answer in ("A", "B", "C", "D"):
            return "ABCD".index(answer)
        print("Please type A, B, C or D.")


def run_quiz(quiz):
    score = 0
    for number, q in enumerate(quiz.questions, 1):
        print(f"\nQ{number}. {q.question}")
        for letter, option in zip("ABCD", q.options):
            print(f"  {letter}) {option}")
        if ask_choice() == q.correct_index:
            score += 1
            print("Correct!")
        else:
            print(f"Wrong. Answer: {'ABCD'[q.correct_index]}) {q.options[q.correct_index]}")
        print(q.explanation)
    print(f"\nFinal score: {score}/{len(quiz.questions)}")


def main():
    if not os.getenv("GROQ_API_KEY"):
        sys.exit("Add GROQ_API_KEY to your .env file.")
    llm = ChatGroq(model=MODEL, temperature=0.3)
    topic = input("Topic: ").strip() or "Python basics"

    deck = generate(llm, FlashcardSet, f"Make exactly 5 beginner flashcards about {topic}.")
    print(f"\n=== Flashcards: {deck.topic} ===")
    for i, card in enumerate(deck.cards, 1):
        print(f"\n{i}. {card.front}")
        input("   Press Enter to flip...")
        print(f"   {card.back}")

    quiz = generate(
        llm, Quiz,
        f"Write exactly 3 multiple-choice questions about {topic}. "
        "Each has 4 different options and one correct answer. "
        "correct_index is 0 for the first option and 3 for the last.",
    )
    print("\n=== Quiz ===")
    run_quiz(quiz)


if __name__ == "__main__":
    main()