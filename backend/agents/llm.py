
import os
import json
from dotenv import load_dotenv
from groq import Groq

load_dotenv()


def client():
    key = os.getenv("GROQ_API_KEY")

    if not key:
        raise RuntimeError("GROQ_API_KEY is missing")

    return Groq(api_key=key, timeout=60.0)


def model():
    return os.getenv(
        "GROQ_MODEL",
        "openai/gpt-oss-20b"
    )


def structured(prompt):

    with client() as ai_client:

        response = ai_client.chat.completions.create(
            model=model(),
            messages=[
                {
                    "role": "system",
                    "content": "Return only valid JSON."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            response_format={"type": "json_object"},
            max_completion_tokens=4096
        )

        return json.loads(
            response.choices[0].message.content
        )
