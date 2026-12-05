import os

from dotenv import load_dotenv
from google import genai

from app.services.llm_providers_services.base import LLMProvider


load_dotenv()


class GeminiProvider(LLMProvider):

    MODEL_NAME = "gemini-3.5-flash-lite"

    def __init__(self):

        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise ValueError("GEMINI_API_KEY is not configured")

        self.client = genai.Client(api_key=api_key)

    async def generate(self, prompt: str) -> str:

        response = await self.client.aio.models.generate_content(
            model=self.MODEL_NAME,
            contents=prompt
        )

        return response.text or ""