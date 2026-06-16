from src.core.loader import load_pdf
from src.core.chunker import chunk_text
from src.core.embeddings import (
    get_embeddings,
    embedding_model
)
from src.core.vector_store import VectorStore

pdf_path = "data/resumes/Keerthana_CloudDevops.pdf"
text = load_pdf(pdf_path)
chunks = chunk_text(text)
embeddings = get_embeddings(chunks)
vector_store = VectorStore(
    dimension = embeddings.shape[1]
)
vector_store.add_embeddings(
    embeddings,
    chunks
)

query = "What are the candidate's skills?"
query_embedding = embedding_model.encode(query)

results = vector_store.search(
    query_embedding,
    k = 3
)

print("\nRetrieved Chunks:\n")

for i, chunk in enumerate(results, 1):
    print(f"\nResult {i}")
    print("-" * 50)
    print(chunk)