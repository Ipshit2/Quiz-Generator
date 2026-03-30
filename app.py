from flask import Flask, request, jsonify
from google import genai
import os
from dotenv import load_dotenv
import json

load_dotenv()

app = Flask(__name__)

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

@app.route("/")
def home():
    return "API Running"

@app.route("/quiz", methods=["POST"])
def quiz():
    topic = request.json.get("topic")

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=f""" Generate 3 MCQ questions on {topic}.
        Return STRICT JSON format:
        [
          {{
            "question": "...",
            "options": ["A", "B", "C", "D"],
            "answer": "..."
          }}
        ]"""
    )

    try:
        clean = response.text.replace("```json", "").replace("```", "").strip()
        data = json.loads(clean)

        return jsonify({
            "quiz": data
        })

    except Exception as e:
        return jsonify({
            "error": "Invalid JSON from AI",
            "raw": response.text
        }), 500

if __name__ == "__main__":
    app.run(debug=True)