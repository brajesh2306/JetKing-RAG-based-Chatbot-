# app/rag_pipeline.py
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings

# 🔹 Load FAISS DB
# app/rag_pipeline.py
def load_vectorstore():
    embedding_model = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    # Correct path
    vectorstore = FAISS.load_local("embeddings/faiss_index", embedding_model, allow_dangerous_deserialization=True)
    return vectorstore


# 🔹 Query Pipeline
def query_rag(user_query: str):
    vectorstore = load_vectorstore()
    docs = vectorstore.similarity_search(user_query, k=1)

    # Top 3 context chunks
    context = "\n".join([d.page_content for d in docs])

    return {
        "query": user_query,
        "context": context
    }
