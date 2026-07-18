from google import genai

from config import GEMINI_API_KEY
from src.prompts import SYSTEM_PROMPT


class GeminiService:

    def __init__(self):

        self.client = genai.Client(api_key=GEMINI_API_KEY)

        self.model = "gemini-2.5-flash"

    def generate_response(self, message: str):

        try:

            prompt = f"""
{SYSTEM_PROMPT}

User Question:
{message}
"""

            response = self.client.models.generate_content(
                model=self.model,
                contents=prompt,
            )

            return response.text.strip()

        except Exception as e:

            return f"❌ Gemini Error:\n\n{str(e)}"