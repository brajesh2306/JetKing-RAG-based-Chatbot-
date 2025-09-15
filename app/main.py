# app/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.rag_pipeline import query_rag

app = FastAPI()

# ✅ Allow frontend (CORS fix)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # yaha tum specific bhi de sakte ho ["http://127.0.0.1:5500"]
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "RAG Chatbot Backend Running ✅"}

@app.post("/rag_query")
def rag_query(input_data: dict):
    user_query = input_data.get("query", "")
    if not user_query:
        return {"error": "Query cannot be empty"}
    result = query_rag(user_query)
    return result
