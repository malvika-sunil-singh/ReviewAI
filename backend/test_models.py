
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

models = [
    "gemini-4-hydrogen",
    "gemini-4-neon",
    "gemini-4-carbon",
    "gemini-3.8-flash"
]

with genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
) as client:

    for model in models:

        print("\nTesting:", model)

        try:
            response = client.models.generate_content(
                model=model,
                contents="Reply with API connection successful."
            )

            print("SUCCESS:", response.text)

        except Exception as e:
            print("FAILED:", str(e))
