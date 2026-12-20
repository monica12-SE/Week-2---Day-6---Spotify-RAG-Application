
import os
from dotenv import load_dotenv

from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_google_genai import ChatGoogleGenerativeAI

# Load environment variables
load_dotenv()

# Initialize Gemini embedding model
embeddings = GoogleGenerativeAIEmbeddings(
    model="models/gemini-embedding-001"
)

# Load existing FAISS database
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VECTOR_STORE_PATH = os.path.join(
    BASE_DIR, "spotify_faiss_index"
)

vector_store = FAISS.load_local(
    VECTOR_STORE_PATH,
    embeddings,
    allow_dangerous_deserialization=True
)


# Function to retrieve relevant information
def retrieve_documents(question: str):

    results = vector_store.similarity_search(
        question,
        k=5
    )

    return results


def answer_question(question: str):

    # Step 1: Retrieve relevant document chunks
    documents = retrieve_documents(question)

    # Step 2: Combine retrieved chunks into context
    context = "\n\n".join(
        document.page_content for document in documents
    )

    # Step 3: Initialize Gemini chat model
    llm = ChatGoogleGenerativeAI(
        model="gemini-3.5-flash-lite",
        temperature=0.2
    )

    # Step 4: Prepare the prompt
    
    prompt = f"""
    You are a document-based question-answering assistant.

    Your task is to answer questions using ONLY the information
    provided in the context extracted from the Spotify-like
    Web Application Architecture PDF.

    STRICT RULES:

    1. Use only facts explicitly available in the context.
    2. Do not use your general knowledge or assumptions.
    3. Do not invent technologies, features, services, or details.
    4. If the answer is not available in the context, respond:
    "The provided document does not contain enough
    information to answer this question."
    5. If the question has multiple parts, answer only the
    parts supported by the context.
    6. Give clear, direct and well-structured answers.
    7. Preserve the technical names mentioned in the document.
    8. Remember this document describes a Spotify-like
    application architecture, not necessarily Spotify's
    actual production architecture.

    CONTEXT:
    {context}

    QUESTION:
    {question}

    ANSWER:
    """
    # Step 5: Generate answer
    response = llm.invoke(prompt)
    # Extract only text from Gemini response
    if isinstance(response.content, list):
        answer = "\n".join(
            block["text"]
            for block in response.content
            if isinstance(block, dict) and block.get("type") == "text"
        )
    else:
        answer = response.content

    # Step 6: Return answer and source documents
    sources = []

    for document in documents:
        sources.append({
            "page": document.metadata.get("page", 0) + 1,
            "content": document.page_content
        })

    return {
        "answer": answer,
        "sources": sources
    }
