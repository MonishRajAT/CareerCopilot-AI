from src.core.ingestion import create_vector_store
from src.analysis.jd_analyzer import JDAnalyzer

pdf_path = "data/jobs/JD_DUMMY.pdf"
vector_store = create_vector_store(pdf_path)
analyzer = JDAnalyzer(vector_store)

print("\nREQUIRED SKILLS\n")
print(analyzer.extract_required_skills())

print("\nJOB SUMMARY\n")
print(analyzer.summarize_job())