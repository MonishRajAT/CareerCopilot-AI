from src.core.loader import load_pdf

pdf_path = "data/resumes/Keerthana_CloudDevops.pdf"
text = load_pdf(pdf_path)

print("=" * 50)
print(text[:1500]) # first 1500 characters
print("=" * 50)