import streamlit as st

from config import APP_NAME, OLLAMA_MODEL
from database import initialize_database
from ai_agent import chat_with_agent


st.set_page_config(page_title=APP_NAME, page_icon="💻", layout="centered")


@st.cache_resource
def setup_database() -> bool:
    """Create tables and sample employees once per server start."""
    initialize_database()
    return True


setup_database()


WELCOME_MESSAGE = (
    "Hello! Welcome to IT Helpdesk.\n\n"
    "I can help you with:\n"
    "1. Checking laptop details\n"
    "2. Creating support tickets\n"
    "3. Checking existing ticket status\n\n"
    "Please tell me what you need."
)


# ---------- Session state ----------

if "messages" not in st.session_state:
    st.session_state.messages = []


def clear_chat():
    st.session_state.messages = []


def build_model_history() -> list:
    """Only real user/assistant turns go to the model (UI error notices are skipped)."""
    return [
        {"role": m["role"], "content": m["content"]}
        for m in st.session_state.messages
        if not m.get("is_error")
    ]


# ---------- Sidebar ----------

with st.sidebar:
    st.header("About")
    st.write(f"Model: `{OLLAMA_MODEL}`")
    st.caption("Sample employee IDs for testing: EMP101, EMP102, EMP103")
    st.button("🗑️ Clear conversation", on_click=clear_chat)


# ---------- Header ----------

st.title("💻 IT Helpdesk AI Assistant")
st.caption("Powered by Ollama and Llama 3.1")


# ---------- Chat history ----------

with st.chat_message("assistant"):
    st.markdown(WELCOME_MESSAGE)

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        if message.get("is_error"):
            st.error(message["content"])
        else:
            st.markdown(message["content"])


# ---------- New message ----------

if user_message := st.chat_input("Ask about your laptop or IT support..."):

    st.session_state.messages.append({"role": "user", "content": user_message})

    with st.chat_message("user"):
        st.markdown(user_message)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                answer = chat_with_agent(build_model_history())
                is_error = False
            except Exception as error:
                answer = (
                    "Unable to connect to the AI service.\n\n"
                    f"Error: {error}\n\n"
                    "Please check whether Ollama is running."
                )
                is_error = True

        if is_error:
            st.error(answer)
        else:
            st.markdown(answer)

    st.session_state.messages.append(
        {"role": "assistant", "content": answer, "is_error": is_error}
    )
