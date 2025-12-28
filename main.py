import streamlit as st
from openai import OpenAI

st.set_page_config(page_title="LLM Chatbot", layout="centered")

st.title("🔐 Secure LLM Chatbot")

# --- Step 1: Ask for API key ---
api_key = st.text_input(
    "Enter your OpenAI API key:",
    type="password",
    help="Your key is used only for this session and is never stored."
)

# Stop execution until key is entered
if not api_key:
    st.info("Please enter your OpenAI API key to start chatting.")
    st.stop()

# --- Step 2: Initialize client ---
client = OpenAI(api_key=api_key)

# --- Step 3: Chat history ---
if "messages" not in st.session_state:
    st.session_state.messages = []

# --- Step 4: Display chat history ---
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# --- Step 5: User input ---
user_input = st.chat_input("Type your message...")

if user_input:
    # Show user message
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    with st.chat_message("user"):
        st.markdown(user_input)

    # --- Step 6: Call OpenAI ---
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = client.responses.create(
                model="gpt-4.1-mini",
                input=user_input
            )

            assistant_reply = response.output_text
            st.markdown(assistant_reply)

    # Save assistant message
    st.session_state.messages.append(
        {"role": "assistant", "content": assistant_reply}
    )
