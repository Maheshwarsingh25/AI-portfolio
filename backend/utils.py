# utils.py
import json
import os
import requests
from dotenv import load_dotenv

load_dotenv()

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

# Load resume from JSON file
with open("resume.json", "r") as f:
    resume_data = json.load(f)

# Convert JSON to string for AI prompt
resume_text = json.dumps(resume_data, indent=2)

def get_ai_response(user_message: str) -> str:
    url = "https://openrouter.ai/api/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json"
    }
    data = {
        "model": "gpt-4o-mini",
        "messages": [
            {"role": "system", "content": f"You are an AI assistant. Use the following resume to answer questions accurately:\n{resume_text}"},
            {"role": "user", "content": user_message}
        ]
    }
    response = requests.post(url, headers=headers, json=data)
    response.raise_for_status()
    return response.json()["choices"][0]["message"]["content"]