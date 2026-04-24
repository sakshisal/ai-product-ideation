import os

# ✅ Updated imports (NEW LangChain structure)
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.document_loaders import TextLoader

from langchain.text_splitter import CharacterTextSplitter

from backend.config import VECTOR_DB_PATH, DATA_PATH


# 🔹 Load embedding model
def get_embeddings():
    return HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )


# 🔹 Create vector database (run once)
def create_vector_db():
    documents = []

    # Load all .txt files
    for file in os.listdir(DATA_PATH):
        if file.endswith(".txt"):
            loader = TextLoader(os.path.join(DATA_PATH, file), encoding="utf-8")
            documents.extend(loader.load())

    if not documents:
        raise ValueError("No documents found in knowledge_base folder.")

    # Split into chunks
    text_splitter = CharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )
    docs = text_splitter.split_documents(documents)

    # Create embeddings
    embeddings = get_embeddings()

    # Create FAISS DB
    db = FAISS.from_documents(docs, embeddings)

    # Save DB
    os.makedirs(VECTOR_DB_PATH, exist_ok=True)
    db.save_local(VECTOR_DB_PATH)

    print("✅ Vector DB created successfully!")


# 🔹 Load vector DB
def load_vector_db():
    embeddings = get_embeddings()

    if not os.path.exists(VECTOR_DB_PATH):
        raise ValueError("Vector DB not found. Run create_vector_db() first.")

    return FAISS.load_local(
        VECTOR_DB_PATH,
        embeddings,
        allow_dangerous_deserialization=True
    )


# 🔹 Retrieve relevant context
def retrieve(query: str, k: int = 3):
    db = load_vector_db()

    results = db.similarity_search(query, k=k)

    return [doc.page_content for doc in results]