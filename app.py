import streamlit as st
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage

st.set_page_config(page_title="My HF Agent")
st.title("🤖 My Hugging Face Agent")

groq_key = st.secrets.get("GROQ_API_KEY")
if not groq_key:
    st.error("Add GROQ_API_KEY to Hugging Face Space secrets")
    st.stop()

llm = ChatGroq(model="llama-3.1-8b-instant", api_key=groq_key)

# New Session button
if st.button("🔄 New Session"):
    st.session_state.messages = []
    st.rerun()

# Chat memory
if "messages" not in st.session_state:
    st.session_state.messages = []

# Show history
for m in st.session_state.messages:
    st.chat_message(m["role"]).write(m["content"])

# New message
if prompt := st.chat_input("Type a message..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    st.chat_message("user").write(prompt)

    response = llm.invoke([HumanMessage(content=prompt)])
    reply = response.content

    st.session_state.messages.append({"role": "assistant", "content": reply})
    st.chat_message("assistant").write(reply)
