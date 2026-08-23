import time
from groq import Groq
from config.config import GROQ_API_KEY

client = Groq(api_key=GROQ_API_KEY)

MAX_RETRIES = 3
RETRY_DELAYS = [2, 5, 15]

def get_llm_response(prompt: str) -> str:
    last_exception = None

    for attempt in range(MAX_RETRIES + 1):
        try:
            response = client.chat.completions.create(
                model="openai/gpt-oss-120b",
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0.3,
                max_tokens=1024
            )

            content = response.choices[0].message.content

            if not content:
                raise RuntimeError("LLM returned an empty response.")

            return content

        except Exception as exc:
            last_exception = exc

            status_code = getattr(exc, "status_code", None)

            # Retry rate-limit errors
            if status_code == 429:
                if attempt < MAX_RETRIES:
                    time.sleep(RETRY_DELAYS[attempt])
                    continue

                raise RuntimeError(
                    "AI service rate limit persisted after multiple retries."
                ) from exc

            # Retry temporary server-side/provider errors
            if status_code in (500, 502, 503, 504):
                if attempt < MAX_RETRIES:
                    time.sleep(RETRY_DELAYS[attempt])
                    continue

                raise RuntimeError(
                    "AI service is temporarily unavailable."
                ) from exc

            # Connection / timeout errors may not expose status_code
            error_name = type(exc).__name__

            if error_name in {
                "APIConnectionError",
                "APITimeoutError",
                "TimeoutError",
                "ConnectionError",
            }:
                if attempt < MAX_RETRIES:
                    time.sleep(RETRY_DELAYS[attempt])
                    continue

                raise RuntimeError(
                    "Unable to connect to the AI service."
                ) from exc

            # Unknown/unexpected error — don't blindly retry
            raise

    raise RuntimeError("LLM request failed.") from last_exception