from src.core.loader import load_pdf
from src.core.chunker import chunk_text
from src.core.embeddings import get_embeddings
from src.core.vector_store import VectorStore
from src.core.retriever import Retriever


pdf_path = "data/resumes/Keerthana_CloudDevops.pdf"

text = load_pdf(pdf_path)

chunks = chunk_text(text)

embeddings = get_embeddings(chunks)

vector_store = VectorStore(
    dimension=embeddings.shape[1]
)

vector_store.add_embeddings(
    embeddings,
    chunks
)

retriever = Retriever(
    vector_store
)

results = retriever.retrieve(
    "What skills does the candidate have?"
)

for i, chunk in enumerate(results, 1):
    print(f"\nResult {i}")
    print("-" * 50)
    print(chunk)