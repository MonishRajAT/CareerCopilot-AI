from config.config import GROQ_API_KEY

print("API key loaded successfully")

if GROQ_API_KEY:
    print(GROQ_API_KEY[:10] + "...")
else:
    print("API Key not found")