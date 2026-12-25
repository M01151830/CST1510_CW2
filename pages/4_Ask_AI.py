
"""
pages/4_Ask_AI.py - Week 12: chat with an AI about your data.
"""

import os
import streamlit as st

from app_model.ai import AI_PROVIDER, ask_ai
from app_model.db import connect_database
from app_model.records import get_all_records
from app_model.session import require_login


st.set_page_config(page_title="Ask AI", layout="wide")

require_login()


def find_api_key():
    """Look for the Groq API key in environment variables or Streamlit secrets."""

    key = os.environ.get("GROQ_API_KEY")

    if key:
        return key

    try:
        return st.secrets["GROQ_API_KEY"]
    except Exception:
        return None


st.title("Ask AI about your data")
st.caption(f"Provider: {AI_PROVIDER}")


api_key = find_api_key()

if not api_key:
    st.error(
        "No Groq API key found. Please configure GROQ_API_KEY "
        "in Streamlit Cloud Secrets."
    )
    st.stop()


conn = connect_database()
df = get_all_records(conn)
conn.close()


if df.empty:
    st.info("The database is empty. No records are available.")
    st.stop()


if "chat" not in st.session_state:
    st.session_state["chat"] = []


for message in st.session_state["chat"]:
    with st.chat_message(message["role"]):
        st.write(message["content"])


question = st.chat_input("Ask a question about your data")


if question:
    with st.chat_message("user"):
        st.write(question)

    with st.spinner("Thinking..."):
        answer = ask_ai(
            question,
            df,
            api_key,
            st.session_state["chat"]
        )

    with st.chat_message("assistant"):
        st.write(answer)

    st.session_state["chat"] += [
        {"role": "user", "content": question},
        {"role": "assistant", "content": answer},
    ]


if st.session_state["chat"] and st.button("Clear chat"):
    st.session_state["chat"] = []
    st.rerun()
