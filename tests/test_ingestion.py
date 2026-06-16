from src.core.ingestion import create_vector_store
from src.core.rag_pipeline import RAGPipeline

pdf_path = "data/resumes/Keerthana_CloudDevops.pdf"
vector_store = create_vector_store(pdf_path)
rag = RAGPipeline(vector_store)
answer = rag.answer_question(
    "What skills does the candidate have?"
)
print(answer)