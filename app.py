"""Day 7: StudyBuddy web app."""
import os

import streamlit as st
from dotenv import load_dotenv
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage

load_dotenv()  # reads GROQ_API_KEY from .env
st.set_page_config(page_title="StudyBuddy", page_icon="📚")

if not os.getenv("GROQ_API_KEY"):
    st.error("Add GROQ_API_KEY to your .env file, then restart the app.")
    st.stop()

from chains import explain_chain                     # Day 4
from chatbot import llm, persona                     # Day 6
from structured import MODEL, ChatGroq, FlashcardSet # Day 5

# session_state survives the reruns Streamlit does on every click
st.session_state.setdefault("history", [])
st.session_state.setdefault("deck", None)

with st.sidebar:
    st.header("Study tools")
    topic = st.text_input("Topic", placeholder="e.g. recursion").strip()
    level = st.selectbox("Level", ["school", "college", "professional"], index=1)
    explain = st.button("Explain", use_container_width=True)
    cards = st.button("Flashcards", use_container_width=True)
    if st.button("Clear chat", use_container_width=True):
        st.session_state.history = []
        st.session_state.deck = None

st.title("📚 StudyBuddy")

question = st.chat_input("Ask Buddy anything")

if (explain or cards) and not topic:
    st.warning("Type a topic in the sidebar first.")

elif explain:
    try:
        with st.spinner("Explaining..."):
            answer = explain_chain.invoke({"topic": topic, "level": level})
        st.session_state.history += [
            HumanMessage(content=f"Explain {topic}"),
            AIMessage(content=answer),
        ]
    except Exception as e:
        st.error(f"API error: {e}")

elif cards:
    try:
        with st.spinner("Making flashcards..."):
            maker = ChatGroq(model=MODEL, temperature=0.3).with_structured_output(
                FlashcardSet, method="json_schema")
            st.session_state.deck = maker.invoke(
                f"Make exactly 5 flashcards about {topic} for a {level} learner.")
    except Exception as e:
        st.error(f"Could not make flashcards. Click again. ({e})")

# Redraw the whole chat on every rerun
for m in st.session_state.history:
    with st.chat_message("user" if m.type == "human" else "assistant"):
        st.markdown(m.content)

if question:
    with st.chat_message("user"):
        st.markdown(question)
    try:
        messages = [SystemMessage(content=persona.content)] + st.session_state.history
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                reply = llm.invoke(messages + [HumanMessage(content=question)])
            st.markdown(reply.content)
        st.session_state.history += [
            HumanMessage(content=question),
            AIMessage(content=reply.content),
        ]
    except Exception as e:
        st.error(f"API error: {e}")

if st.session_state.deck:
    st.subheader(f"Flashcards: {st.session_state.deck.topic}")
    for i, card in enumerate(st.session_state.deck.cards, 1):
        with st.expander(f"{i}. {card.front}"):
            st.write(card.back)