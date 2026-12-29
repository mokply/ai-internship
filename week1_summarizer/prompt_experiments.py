import os
import json
import time

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

MODEL = "gemini-3.5-flash-lite"

notes = """Photosynthesis is the process by which green plants use sunlight,
water and carbon dioxide to make glucose and release oxygen. It happens in
chloroplasts, which contain chlorophyll."""

prompts = {
    "B": f"""Summarise these notes.

Return JSON with exactly these keys:
"summary": a string of at most 3 sentences,
"key_terms": a list of up to 5 important terms.

Notes:
{notes}""",

    "C": f"""Summarise these notes.

Return JSON with exactly these keys:
"summary": a string of at most 3 sentences,
"key_terms": a list of up to 5 important terms.

Example:
Input: Plants need sunlight and water to grow.
Output: {{"summary": "Plants use sunlight and water to grow.",
"key_terms": ["sunlight", "water"]}}

Now summarise:
{notes}"""
}

for version, prompt in prompts.items():

    print(f"\n========== VERSION {version} ==========")

    for attempt in range(1, 4):

        print(f"\nAttempt {attempt}:")

        try:
            response = client.models.generate_content(
                model=MODEL,
                contents=prompt,
                config=types.GenerateContentConfig(
                    response_mime_type="application/json"
                )
            )

            print(response.text)

            try:
                data = json.loads(response.text)
                print("Valid JSON: YES")
                print("Required keys present:",
                      "summary" in data and "key_terms" in data)

            except json.JSONDecodeError:
                print("Valid JSON: NO")

        except Exception as error:
            print("API request failed:", error)
            print("This attempt could not be evaluated.")

        if attempt < 3:
            print("\nWaiting 10 seconds...")
            time.sleep(10)

    print(f"\nVersion {version} completed.")

print("\nAll experiments finished!")