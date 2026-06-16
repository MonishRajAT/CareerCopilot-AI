from src.core.ingestion import create_vector_store
from src.analysis.resume_analyzer import ResumeAnalyzer

pdf_path = "data/resumes/Keerthana_CloudDevops.pdf"
vector_store = create_vector_store(pdf_path)
analyzer = ResumeAnalyzer(vector_store)

print("\nSKILLS\n")
print(analyzer.extract_skills())

print("\nPROJECTS\n")
print(analyzer.extract_projects())

print("\nSUMMARY\n")
print(analyzer.summarize_candidate())