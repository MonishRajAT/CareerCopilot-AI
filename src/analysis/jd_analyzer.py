from src.core.rag_pipeline import RAGPipeline

class JDAnalyzer:
    def __init__(self, vector_store):
        self.rag = RAGPipeline(vector_store)

    def extract_required_skills(self):
        return self.rag.answer_question(
            """
            List all required technical skills,
            tools, frameworks and qualifications
            mentioned in the job description.
            """
        )

    def summarize_job(self):
        return self.rag.answer_question(
            """
            Give a concise summary of the job role,
            responsibilities and expectations.
            """
        )