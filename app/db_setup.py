import os
from langchain.text_splitter import CharacterTextSplitter
from langchain_community.document_loaders import TextLoader
from langchain_community.vectorstores import FAISS
from sentence_transformers import SentenceTransformer

# Step 1: Load documents
def load_documents(data_path="data"):
    docs = []
    for file in os.listdir(data_path):
        if file.endswith(".txt"):
            loader = TextLoader(os.path.join(data_path, file), encoding="utf-8")  # ✅ utf-8 fix
            docs.extend(loader.load())
    return docs

# Step 2: Split documents into chunks
def split_documents(documents):
    splitter = CharacterTextSplitter(
        chunk_size=300,
        chunk_overlap=50,
        separator="\n"
    )
    return splitter.split_documents(documents)

# Step 3: Wrapper for embeddings
class SentenceTransformerEmbeddings:
    def __init__(self, model_name="all-MiniLM-L6-v2"):
        self.model = SentenceTransformer(model_name)

    def embed_documents(self, texts):
        return self.model.encode(texts, show_progress_bar=True).tolist()

    def embed_query(self, text):
        return self.model.encode([text])[0].tolist()

# Step 4: Save Vector DB
def build_vector_db(data_path="data", db_path="embeddings/faiss_index"):
    docs = load_documents(data_path)
    chunks = split_documents(docs)

    texts = [chunk.page_content for chunk in chunks]

    embedding_function = SentenceTransformerEmbeddings()

    # ✅ This is the clean & correct way
    vectorstore = FAISS.from_texts(texts, embedding_function)

    vectorstore.save_local(db_path)
    print(f"✅ Vector DB saved at {db_path}")

if __name__ == "__main__":
    build_vector_db()
