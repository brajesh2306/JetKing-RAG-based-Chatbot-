# app/rag_pipeline.py
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
import google.generativeai as genai

# 🔹 Yaha apni Gemini API key daalo
GEMINI_API_KEY = "AIzaSyDkIzwjkHR_lSziUIjyWuvu9uiLEeZCiU8"

# 🔹 Configure Gemini
genai.configure(api_key=GEMINI_API_KEY)

# 🔹 Load FAISS DB
def load_vectorstore():
    embedding_model = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    vectorstore = FAISS.load_local("embeddings/faiss_index", embedding_model, allow_dangerous_deserialization=True)
    return vectorstore

# 🔹 Query Pipeline with RAG
def query_rag(user_query: str):
    vectorstore = load_vectorstore()
    docs = vectorstore.similarity_search(user_query, k=3)

    # Context from retriever
    context = "\n".join([d.page_content for d in docs])

    # Prompt for Gemini
    prompt = f"""
    You are a helpful assistant for Jetking courses.
    Answer the question based only on the given context.
    If the answer is not in context, say "Sorry, I don’t have that info."

    Context:
    {context}

    Question:
    {user_query}

    Answer:
    """

    model = genai.GenerativeModel("gemini-1.5-flash")
    response = model.generate_content(prompt)

    return {
        "query": user_query,
        "answer": response.text
    }
