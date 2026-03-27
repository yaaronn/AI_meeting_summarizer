from openai import OpenAI
import os
from dotenv import load_dotenv
import json

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)

def analyze_meeting(transcript):
    prompt = f"""
    Analyze the meeting transcript and return structured JSON.

    Requirements:
    - Summary (short)
    - Key discussion points
    - Action items with:
        task
        responsible person
        deadline (if mentioned, else null)

    Transcript:
    {transcript}

    Return ONLY valid JSON:
    {{
        "summary": "...",
        "key_points": ["...", "..."],
        "actions": [
            {{
                "task": "...",
                "person": "...",
                "deadline": "..."
            }}
        ]
    }}
    """

    response = client.chat.completions.create(
        model="openai/gpt-4o-mini",  # 🔥 FREE / cheap model
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.3
    )

    content = response.choices[0].message.content

    try:
        return json.loads(content)
    except:
        return {"error": "Invalid JSON response", "raw": content}