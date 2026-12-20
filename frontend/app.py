
import streamlit as st
import requests
import os

st.set_page_config(
    page_title="Spotify RAG Assistant",
    page_icon="🎵",
    layout="centered"
)

st.title("🎵 Spotify Architecture Assistant")
st.write("Ask questions about the Spotify Web Application Architecture.")

API_URL = os.getenv("API_URL", "http://127.0.0.1:8000/ask")

# Store conversation history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
question = st.chat_input("Ask something about Spotify architecture...")

if question:
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Searching the PDF and generating an answer..."):
            try:
                response = requests.post(
                    API_URL,
                    json={"question": question},
                    timeout=120
                )

                response.raise_for_status()
                result = response.json()

                answer = result["answer"]
                st.markdown(answer)

                with st.expander("View source documents"):
                    for source in result["sources"]:
                        st.write(f"PDF Page: {source['page']}")
                        st.write(source["content"])

            except requests.exceptions.RequestException as error:
                answer = f"Backend connection error: {error}"
                st.error(answer)

            except (KeyError, ValueError) as error:
                answer = f"Unexpected API response: {error}"
                st.error(answer)

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })
