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
            loader = TextLoader(os.path.join(data_path, file))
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

# Step 3: Create embeddings
def create_embeddings():
    return SentenceTransformer("all-MiniLM-L6-v2")

# Step 4: Save Vector DB
def build_vector_db(data_path="data", db_path="embeddings/faiss_index"):
    docs = load_documents(data_path)
    chunks = split_documents(docs)

    model = create_embeddings()

    # Convert texts to embeddings
    texts = [chunk.page_content for chunk in chunks]
    vectors = model.encode(texts)

    # Store in FAISS
    vectorstore = FAISS.from_embeddings(vectors, texts)

    # Save
    vectorstore.save_local(db_path)
    print(f"✅ Vector DB saved at {db_path}")

if __name__ == "__main__":
    build_vector_db()
