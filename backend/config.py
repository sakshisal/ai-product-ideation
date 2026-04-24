import os

# Model configs
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
LLM_MODEL = "gpt2"

# Paths
VECTOR_DB_PATH = "data/embeddings"
DATA_PATH = "backend/rag/knowledge_base"

# Device
DEVICE = "cuda" if os.environ.get("USE_CUDA") else "cpu"