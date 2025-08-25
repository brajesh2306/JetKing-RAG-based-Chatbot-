from fastapi import FastAPI
from pydantic import BaseModel

# FastAPI instance
app = FastAPI()

# Input schema
class Query(BaseModel):
    question: str

# Root route
@app.get("/")
def home():
    return {"message": "Jetking Chatbot Backend is running!"}

# Q&A endpoint (dummy reply for now)
@app.post("/ask")
def ask_bot(query: Query):
    return {
        "question": query.question,
        "reply": f"Dummy reply for: {query.question}"
    }
