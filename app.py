
from pathlib import Path
from flask import Flask, render_template, request, jsonify
from google import genai
from google.genai import errors
from google.genai.types import GenerateContentConfig
from dotenv import dotenv_values

app = Flask(__name__)

env_path = Path(__file__).resolve().parent / ".env"

config = dotenv_values(env_path)

API_KEY = (config.get("GEMINI_API_KEY") or "").strip()
MODEL = (config.get("GEMINI_MODEL") or "").strip()

if not MODEL:
    raise ValueError("Gemini model is missing in .env file")

if not API_KEY:
    raise ValueError("Gemini API key is missing in .env file")

client = genai.Client(api_key=API_KEY)

REPLY_LANGUAGES = {
    "en-IN": "English",
    "en-US": "English",
    "ta-IN": "Tamil",
    "hi-IN": "Hindi",
    "te-IN": "Telugu",
    "kn-IN": "Kannada",
}


# Home page
@app.route("/")
def home():
    return render_template("index.html")


# Chatbot route
@app.route("/chat", methods=["POST"])
def chat():

    try:
        data = request.get_json(silent=True)
        if not isinstance(data, dict):
            return jsonify({"error": "Expected a JSON object"}), 400

        user_message = data.get("message", "")

        if not isinstance(user_message, str):
            return jsonify({"error": "Invalid message"}), 400

        user_message = user_message.strip()

        if not user_message:
            return jsonify({
                "error": "Please enter a message"
            }), 400

        if len(user_message) > 10000:
            return jsonify({
                "error": "Message is too long"
            }), 400

        language = data.get("language")
        if language is not None and (
            not isinstance(language, str) or language not in REPLY_LANGUAGES
        ):
            return jsonify({"error": "Invalid reply language"}), 400

        generation_config = (
            GenerateContentConfig(
                system_instruction=f"Please answer in {REPLY_LANGUAGES[language]}."
            )
            if language is not None
            else None
        )
        response = client.models.generate_content(
            model=MODEL,
            contents=user_message,
            config=generation_config,
        )

        return jsonify({
            "reply": response.text or "No response received."
        })

    except errors.APIError as e:

        print("\n========== GEMINI API ERROR ==========")

        print("Error code:", e.code)

        print("Error message:", e.message)

        print("Selected model:", MODEL)

        print("======================================\n")

        error_messages = {
            400: "Invalid API request or API key.",
            401: "API authentication failed.",
            403: "API access denied.",
            404: "Gemini model not available.",
            429: "API quota or rate limit exceeded.",
            500: "Google server internal error.",
            503: "Gemini service temporarily unavailable."
        }

        return jsonify({
            "error": error_messages.get(
                e.code,
                "Gemini API request failed."
            ),
            "code": e.code
        }), 502


    except Exception as e:

        print("Error type:", type(e).__name__)

        return jsonify({
            "error": "Something went wrong."
        }), 500


# Start Flask server
if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
