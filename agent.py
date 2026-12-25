
import os
from dotenv import load_dotenv
from google import genai

load_dotenv(override=True)

api_key = os.getenv("GEMINI_API_KEY", "").strip()

if not api_key:
    raise ValueError("Gemini API key is missing in .env")

client = genai.Client(api_key=api_key)

def ask_agent(question):
    response = client.interactions.create(
        model="gemini-3.5-flash-lite",
        input=question,
        system_instruction=(
            "You are a helpful Cloud AI Assistant. "
            "Explain cloud computing, Python, AWS, Azure, "
            "Google Cloud and technology in simple English."
        )
    )

    return response.output_text
