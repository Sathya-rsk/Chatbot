
from pathlib import Path
from dotenv import dotenv_values
from google import genai
from google.genai import errors

# Load .env file
env_path = Path(__file__).resolve().parent / ".env"

config = dotenv_values(env_path)

# Retrieve API key and model
API_KEY = (config.get("GEMINI_API_KEY") or "").strip()

MODEL = (config.get("GEMINI_MODEL") or "").strip()

print("API key found:", bool(API_KEY))
print("Selected model:", MODEL)

if not API_KEY:
    raise ValueError("API key is missing")

if not MODEL:
    raise ValueError("Model name is missing")

# Initialize Gemini client
client = genai.Client(api_key=API_KEY)

try:

    print("\nSending request to Gemini...\n")

    response = client.models.generate_content(
        model=MODEL,
        contents="Hello, how are you?"
    )

    print("SUCCESS: Gemini is working")

    print("\nGemini response:")
    print(response.text)

except errors.APIError as e:

    print("\nFAILED: Gemini API error")

    print("Error code:", e.code)

    print("Error message:", e.message)

except Exception as e:

    print("Error type:", type(e).__name__)

    print("Error message:", str(e))
