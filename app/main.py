# app/main.py
from fastapi import FastAPI
from app.rag_pipeline import query_rag

app = FastAPI()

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
