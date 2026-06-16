from src.core.loader import load_pdf
from src.core.chunker import chunk_text
from src.core.embeddings import get_embeddings

pdf_path = "data/resumes/Keerthana_CloudDevops.pdf"
text = load_pdf(pdf_path)
chunks = chunk_text(text)
embeddings = get_embeddings(chunks)

print("Number of Chunks: ", len(chunks))
print("Embedding Shape: ", embeddings.shape)

print("\nFirst 10 Values of first embedding: \n")
print(embeddings[0][:10])