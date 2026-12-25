import os
import streamlit as st
import requests
from engine import chat

st.set_page_config(page_title="Nexora AI", page_icon="✨")
st.title("Nexora AI")
st.caption("Local and cloud AI in one interface")
mode = st.sidebar.radio("Mode", ["Offline", "Online", "Auto"])
local = st.sidebar.text_input("Ollama model", "llama3.2")
cloud = st.sidebar.text_input("Cloud model", "openrouter/free")
key = st.sidebar.text_input("OpenRouter API key", value=os.getenv("OPENROUTER_API_KEY", ""), type="password")
consent = st.sidebar.checkbox("Allow Auto mode to send conversation to cloud if local fails")
if "messages" not in st.session_state:
    st.session_state.messages = []
if st.sidebar.button("Clear chat"):
    st.session_state.messages = []
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
if prompt := st.chat_input("Ask Nexora"):
    messages = st.session_state.messages + [{"role": "user", "content": prompt}]
    try:
        with st.spinner("Thinking..."):
            if mode == "Online":
                answer = chat(messages, cloud, key, True)
            else:
                try:
                    answer = chat(messages, local)
                except requests.RequestException:
                    if mode != "Auto" or not consent:
                        raise
                    answer = chat(messages, cloud, key, True)
        st.session_state.messages = messages + [{"role": "assistant", "content": answer}]
        st.rerun()
    except (requests.RequestException, ValueError, KeyError, IndexError):
        st.error("Request failed. Check model availability, network and credentials.")
