import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def ask_ai(question):

    try:
        response = client.models.generate_content(
            model="gemini-1.5-flash",
            contents=f"Answer in one word only: {question}"
        )

        return response.text.strip()

    except Exception as e:
        print("Gemini Error:", str(e))
        raise Exception("AI API failed")
