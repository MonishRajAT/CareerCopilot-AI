from src.core.loader import load_pdf
from src.core.chunker import chunk_text

pdf_path = "data/resumes/Keerthana_CloudDevops.pdf"

text = load_pdf(pdf_path)

chunks = chunk_text(text)

print(f"\nTotal Chunks: {len(chunks)}\n")

for i, chunk in enumerate(chunks[:3]):
    print(f"\nChunk {i+1}")
    print("-" * 50)
    print(chunk)