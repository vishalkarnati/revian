import httpx

from app.services.llm_providers_services.base import LLMProvider


class OllamaProvider(LLMProvider):

    OLLAMA_URL = "http://localhost:11434/api/generate"

    MODEL_NAME = "qwen2.5:0.5b"

    async def generate(self, prompt: str) -> str:

        payload = {
            "model": self.MODEL_NAME,
            "prompt": prompt,
            "stream": False
        }

        async with httpx.AsyncClient(timeout=120.0) as client:

            response = await client.post(
                self.OLLAMA_URL,
                json=payload
            )

            response.raise_for_status()

            result = response.json()

            return result["response"]