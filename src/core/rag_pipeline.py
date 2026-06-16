from src.core.retriever import Retriever
from src.core.llm import get_llm_response

class RAGPipeline:
    def __init__(self, vector_store):
        self.retriever = Retriever(vector_store)

    def answer_question(self, question):
        retrieved_chunks = self.retriever.retrieve(
            question,
            k = 3
        )
        context = "\n\n".join(retrieved_chunks)
        prompt = f"""
You are a resume analysis assistant.

Answer the question ONLY using the provided context.

Context:
{context}

Question:
{question}

Answer:
"""
        answer = get_llm_response(prompt)
        return answer