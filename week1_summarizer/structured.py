import os
import json
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

MODEL = "gemini-3.5-flash-lite"

notes = """Photosynthesis is the process by which green plants use sunlight,
water and carbon dioxide to make glucose and release oxygen. It happens in
chloroplasts, which contain chlorophyll."""

prompt = f"""Summarise these notes for a student revising for an exam.
Return JSON with exactly these keys:
"summary": a string of at most 3 sentences,
"key_terms": a list of up to 5 important terms.
Notes:
{notes}"""

response = client.models.generate_content(
    model=MODEL,
    contents=prompt,
    config=types.GenerateContentConfig(
        system_instruction="You are a precise study assistant. Use only the given notes.",
        response_mime_type="application/json",
    ),
)

data = json.loads(response.text)

print(data["summary"])
print(data["key_terms"])