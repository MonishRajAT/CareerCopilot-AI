from groq import Groq
from config.config import GROQ_API_KEY

client = Groq(api_key=GROQ_API_KEY)

def get_llm_response(prompt: str) -> str:
    response = client.chat.completions.create(
        model = "llama-3.3-70b-versatile",
        messages = [
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature = 0.3,
        max_tokens = 1024
    )
    return response.choices[0].message.content