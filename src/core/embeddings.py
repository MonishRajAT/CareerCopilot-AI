from sentence_transformers import SentenceTransformer

embedding_model = SentenceTransformer(
    "BAAI/bge-small-en-v1.5"
)

def get_embeddings(texts):
    return embedding_model.encode(texts)