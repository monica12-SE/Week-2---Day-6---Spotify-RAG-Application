# 🎵 Spotify Architecture Assistant – RAG Application

## 📌 Project Overview

Spotify Architecture Assistant is a Retrieval-Augmented Generation (RAG) application that allows users to ask questions about Spotify Web Application Architecture.

The application retrieves relevant information from a provided PDF document and uses Google Gemini to generate context-based answers.

The application is built using Python, LangChain, FAISS, FastAPI, Streamlit and Docker.

## 🎯 Project Objectives

- Build a document-based question-answering application.
- Extract and process information from a PDF document.
- Generate embeddings using Google Gemini.
- Store and retrieve document embeddings using FAISS.
- Develop a REST API using FastAPI.
- Create an interactive chat interface using Streamlit.
- Containerise and deploy the application using Docker Compose.

## 🏗️ Application Architecture

The application follows this workflow:

1. PDF document is loaded and extracted.
2. Extracted text is split into smaller chunks.
3. Google Gemini generates embeddings.
4. FAISS stores the document embeddings.
5. User submits a question through the Streamlit interface.
6. FastAPI receives the question.
7. FAISS retrieves the most relevant document chunks.
8. Google Gemini generates an answer using the retrieved context.
9. The answer and source information are displayed in Streamlit.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Google Gemini API | Embeddings and answer generation |
| LangChain | RAG pipeline orchestration |
| FAISS | Vector database |
| FastAPI | Backend REST API |
| Streamlit | Frontend chat interface |
| Docker | Application containerisation |
| Docker Compose | Multi-container management |
| PyPDF | PDF document processing |

## 📁 Project Structure

```text
Spotify_RAG_Application/
│
├── backend/
│   ├── main.py
│   ├── rag_pipeline.py
│   ├── requirements.txt
│   └── Dockerfile
│
├── frontend/
│   ├── app.py
│   ├── requirements.txt
│   └── Dockerfile
│
├── spotify_faiss_index/
│
├── load_document.py
├── split_document.py
├── create_embeddings.py
├── create_vector_store.py
├── search_vector_store.py
│
├── spotify_web_app_architecture.pdf
├── docker-compose.yml
├── .dockerignore
├── .gitignore
├── .env
└── README.md
```

## ⚙️ Prerequisites

- Python 3.12 or later
- Docker Desktop
- Docker Compose
- Google Gemini API key

## 🔑 Environment Configuration

Create a `.env` file in the project root directory.

Add your Google Gemini API key:

```env
GOOGLE_API_KEY=your_google_api_key
```

**Important:** Never upload your `.env` file or expose your API key in GitHub.

## 🚀 Running the Application Using Docker

### Step 1: Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Spotify_RAG_Application
```

### Step 2: Configure environment variables

Create the `.env` file and add your Google Gemini API key.

### Step 3: Build Docker images

```bash
docker compose build
```

### Step 4: Start the application

```bash
docker compose up
```

### Step 5: Access the application

- Frontend: http://localhost:8501
- Backend API: http://localhost:8000
- FastAPI Swagger Documentation: http://localhost:8000/docs

## 🧪 Functional Testing

The following test cases were successfully verified:

| Test Case | Expected Behaviour | Result |
|---|---|---|
| Identify playlist database | Retrieve PostgreSQL information | Passed |
| Identify music search technology | Retrieve Elasticsearch/OpenSearch | Passed |
| Identify backend technologies | Retrieve backend technology details | Passed |
| Ask an unrelated question | Indicate insufficient document information | Passed |

## ⭐ Key Features

- PDF-based knowledge retrieval.
- Context-grounded AI responses.
- Semantic similarity search using FAISS.
- Gemini-powered answer generation.
- Interactive conversational interface.
- Source document visibility.
- Docker-based deployment.
- Separate frontend and backend services.

## 📚 Learning Outcomes

Through this project, I gained practical experience in:

- Understanding Retrieval-Augmented Generation.
- Working with LLMs and embedding models.
- Building vector databases.
- Developing REST APIs.
- Integrating frontend and backend applications.
- Containerising Python applications.
- Deploying multi-service applications using Docker Compose.
- Testing AI-generated answers against source documents.

## 👩‍💻 Author

Developed as a hands-on AI application project to explore RAG, LLM integration, vector databases and Docker deployment.

---

**Spotify Architecture Assistant – Ask. Retrieve. Understand.** 🎵