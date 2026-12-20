
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from backend.rag_pipeline import answer_question

app = FastAPI(
    title="Spotify RAG Application",
    description="Ask questions about Spotify architecture",
    version="1.0.0"
)


# Define the question request structure
class QuestionRequest(BaseModel):
    question: str


# Root endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to Spotify RAG Application!",
        "status": "Backend is running successfully"
    }


# Question and answer endpoint
@app.post("/ask")
def ask_question(request: QuestionRequest):

    if not request.question.strip():
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty"
        )

    try:
        result = answer_question(request.question)
        return result

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )
