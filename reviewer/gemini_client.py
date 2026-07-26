from google import genai
from google.genai import types
from dotenv import load_dotenv
import json
import os
import traceback

import streamlit as st
from dotenv import load_dotenv
import os

load_dotenv()

# Try Streamlit Cloud secrets first
api_key = st.secrets.get("GOOGLE_API_KEY")

# Fall back to local .env
if not api_key:
    api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    raise Exception("GOOGLE_API_KEY not found. Add it to Streamlit Secrets or .env")

client = genai.Client(api_key=api_key)

PROMPT = """
You are a Senior Software Engineer and Professional Code Reviewer.

Analyze the given source code thoroughly.

Return ONLY valid JSON.

Rules:
- overall_score, bugs, security, performance, maintainability and readability must be integers from 0 to 10.
- strengths must be an array of strings.
- weaknesses must be an array of strings.
- recommendations must be an array of strings.
- summary should be a short paragraph.
- review should be a detailed markdown review.

Return exactly this schema:

{
  "overall_score": 0,
  "bugs": 0,
  "security": 0,
  "performance": 0,
  "maintainability": 0,
  "readability": 0,
  "strengths": [],
  "weaknesses": [],
  "recommendations": [],
  "summary": "",
  "review": ""
}
"""


def review_code(code: str):
    try:

        print("=" * 80)
        print("Starting Gemini Review...")
        print("Code Length:", len(code))
        print("=" * 80)

        response = client.models.generate_content(
            model="gemini-3.5-flash",
            contents=PROMPT + "\n\n" + code,
            config=types.GenerateContentConfig(
                temperature=0.2,
                response_mime_type="application/json",
            ),
        )

        print("=" * 80)
        print("RAW RESPONSE")
        print(response)
        print("=" * 80)

        text = response.text

        if not text:
            raise Exception("Gemini returned an empty response.")

        print("=" * 80)
        print("JSON RESPONSE")
        print(text)
        print("=" * 80)

        data = json.loads(text)

        required = {
            "overall_score": 0,
            "bugs": 0,
            "security": 0,
            "performance": 0,
            "maintainability": 0,
            "readability": 0,
            "strengths": [],
            "weaknesses": [],
            "recommendations": [],
            "summary": "",
            "review": "",
        }

        for key, value in required.items():
            if key not in data:
                data[key] = value

        return data

    except Exception as e:

        print("=" * 80)
        print("ERROR OCCURRED")
        traceback.print_exc()
        print("=" * 80)

        return {
            "overall_score": 0,
            "bugs": 0,
            "security": 0,
            "performance": 0,
            "maintainability": 0,
            "readability": 0,
            "strengths": [],
            "weaknesses": [],
            "recommendations": [],
            "summary": str(e),
            "review": str(e),
        }