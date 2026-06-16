from src.core.rag_pipeline import RAGPipeline

class ResumeAnalyzer:
    def __init__(self, vector_store):
        self.rag = RAGPipeline(vector_store)

    def extract_skills(self):
        return self.rag.answer_question(
            "List all technical and soft skills present in the resume."
        )
    
    def extract_projects(self):
        return self.rag.answer_question(
            "List all projects mentioned in the resume."
        )
    
    def summarize_candidate(self):
        return self.rag.answer_question(
            "Give a professional summary of the candidate."
        )