from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GOOGLE_API_KEY")
)


def ask_about_code(code, question):

    prompt = f"""
You are an expert software engineer.

Here is the code:

{code}

User Question:

{question}

Give a clear and practical answer.
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=prompt
    )

    return response.text