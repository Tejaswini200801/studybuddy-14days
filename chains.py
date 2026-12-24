from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_groq import ChatGroq

load_dotenv()

model = ChatGroq(model="openai/gpt-oss-20b", temperature=0.3)
parser = StrOutputParser()

# 1. Prompt template with two blanks: {topic} and {level}
explain_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a patient teacher. Match the learner's level: "
               "school, college or professional."),
    ("human", "Explain {topic} to a {level} level learner in under 150 words."),
])

# 2. First chain: prompt | model | parser
explain_chain = explain_prompt | model | parser

# 3. Second prompt works on the first chain's output
revision_prompt = ChatPromptTemplate.from_template(
    "Give exactly three short revision points for this explanation:\n\n{explanation}"
)

# assign() keeps the earlier keys and adds a new one at each step
study_chain = (
    RunnablePassthrough.assign(explanation=explain_chain)
    | RunnablePassthrough.assign(points=revision_prompt | model | parser)
)

if __name__ == "__main__":
    inputs = [
        {"topic": "photosynthesis", "level": "school"},
        {"topic": "recursion", "level": "college"},
        {"topic": "vector databases", "level": "professional"},
    ]

    # 4. batch() runs all inputs concurrently and keeps their order
    results = study_chain.batch(inputs, config={"max_concurrency": 3})

    for r in results:
        print(f"\n=== {r['topic']} ({r['level']}) ===")
        print(r["explanation"])
        print("\nRevision points:")
        print(r["points"])