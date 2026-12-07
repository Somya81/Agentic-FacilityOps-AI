import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai

print("Starting Gemini test...", flush=True)

PROJECT_DIR = Path(__file__).resolve().parents[1]
load_dotenv(PROJECT_DIR / ".env")

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env")

print("API key loaded. Connecting to Gemini...", flush=True)

client = genai.Client(api_key=api_key)

try:
    print("Sending request to Gemini...", flush=True)

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents="Explain predictive maintenance in two simple sentences."
    )

    print("\nGemini Response:")
    print(response.text)

except Exception as e:
    print("\nGemini API Error:")
    print(type(e).__name__)
    print(e)

finally:
    client.close()