import os
from google import genai
from google.genai import types

class LLMClient:
    def __init__(self, model="gemini-2.0-flash"):
        api_key = os.getenv("GOOGLE_API_KEY")
        if not api_key:
            raise ValueError("GOOGLE_API_KEY missing in .env")
        
        self.client = genai.Client(api_key=api_key)
        self.model = model

    async def ask(self, message: str) -> str:
        response = self.client.models.generate_content(
            model=self.model,
            contents=[message]
            # tools=tools
        )

        return response.text
