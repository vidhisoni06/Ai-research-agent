import os
import time

from dotenv import load_dotenv
from google import genai
from google.genai import errors

load_dotenv()

RETRY_CODES = {429, 500, 503}  # limit reached or server problem
WAITS = [5, 15]  # seconds to wait before each retry


def ask_llm(prompt):
    """Send a prompt to Gemini, retrying if it is busy."""
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY is missing. Check your .env file.")

    client = genai.Client(api_key=api_key)
    models = [
        os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite"),
        os.getenv("GEMINI_FALLBACK_MODEL", "gemini-3.1-flash-lite"),
    ]

    for model in models:
        for attempt in range(len(WAITS) + 1):
            try:
                response = client.models.generate_content(
                    model=model, contents=prompt
                )
                if not response.text:
                    raise RuntimeError("Gemini returned an empty reply.")
                return response.text
            except errors.APIError as error:
                if error.code not in RETRY_CODES:
                    raise  # retrying won't fix a bad key or model name
                last_error = error
                if attempt < len(WAITS):
                    time.sleep(WAITS[attempt])

    raise RuntimeError(f"Gemini is unavailable. Try later. ({last_error})")


if __name__ == "__main__":
    print(ask_llm("Explain an AI agent in one simple sentence."))