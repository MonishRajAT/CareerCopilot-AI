from src.core.loader import load_pdf
from src.core.chunker import chunk_text
from src.core.embeddings import get_embeddings
from src.core.vector_store import VectorStore
from src.core.rag_pipeline import RAGPipeline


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
rag = RAGPipeline(
    vector_store
)

question = "What skills does the candidate have?"
answer = rag.answer_question(question)

print("\nQuestion:")
print(question)

print("\nAnswer:")
print(answer)