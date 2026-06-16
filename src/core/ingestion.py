from src.core.loader import load_pdf
from src.core.chunker import chunk_text
from src.core.embeddings import get_embeddings
from src.core.vector_store import VectorStore


def create_vector_store(pdf_path: str):
    text = load_pdf(pdf_path)
    if not text.strip():
        raise ValueError(
            f"No text could be extracted from: {pdf_path}"
        )

    chunks = chunk_text(text)
    if len(chunks) == 0:
        raise ValueError(
            f"No chunks generated from: {pdf_path}"
        )

    embeddings = get_embeddings(chunks)
    if len(embeddings) == 0:
        raise ValueError(
            f"No embeddings generated from: {pdf_path}"
        )

    vector_store = VectorStore(
        dimension=embeddings.shape[1]
    )
    vector_store.add_embeddings(
        embeddings,
        chunks
    )

    return vector_store