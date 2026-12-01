
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

model = os.getenv(
    "GROQ_MODEL",
    "llama-3.3-70b-versatile"
)

try:
    print("Testing Groq API...")
    print("Model:", model)

    response = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "user",
                "content": "Reply with Groq API connected successfully."
            }
        ],
        temperature=0.2,
        max_completion_tokens=100
    )

    print("\nSUCCESS!")
    print(response.choices[0].message.content)

except Exception as e:
    print("\nFAILED!")
    print(str(e))
