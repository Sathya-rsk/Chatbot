
from pathlib import Path
from dotenv import dotenv_values
from google import genai

# Read the .env file
env_path = Path(__file__).resolve().parent / ".env"
config = dotenv_values(env_path)

# Retrieve API key
API_KEY = (config.get("GEMINI_API_KEY") or "").strip()

if not API_KEY:
    raise ValueError("API key is missing")

# Connect to Google Gemini
client = genai.Client(api_key=API_KEY)

print("API key loaded successfully!")
print("\nAvailable Gemini models:\n")

# Display models supporting content generation
for model in client.models.list():

    if "generateContent" in (model.supported_actions or []):
        print(model.name)
