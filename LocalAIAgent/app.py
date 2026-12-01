import streamlit as st
from agent import create_agent

st.set_page_config(
    page_title="Local AI Agent",
    page_icon="🤖"
)

st.title("🤖 Local AI Agent")
st.caption("Powered by Hugging Face smolagents + Ollama")

if "agent" not in st.session_state:
    with st.spinner("Initializing local AI agent..."):
        st.session_state.agent = create_agent()

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Ask your AI agent anything..."):

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                response = st.session_state.agent.run(
                    prompt,
                    reset=False
                )

                answer = str(response)
                st.markdown(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as e:
                st.error(f"Error: {e}")
