from pathlib import Path
from dotenv import dotenv_values

env_path = Path(__file__).resolve().parent / ".env"

print("File location:", env_path)
print("File exists:", env_path.exists())

config = dotenv_values(env_path)

API_KEY = (config.get("GEMINI_API_KEY") or "").strip()

print("API key found:", bool(API_KEY))
print("API key length:", len(API_KEY))

if API_KEY:
    print("SUCCESS: API key loaded")
else:
    print("FAILED: API key not loaded")