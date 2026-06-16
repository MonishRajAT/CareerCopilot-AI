from src.core.llm import get_llm_response

response = get_llm_response(
    "Explain RAG in 3 lines."
)
print(response)