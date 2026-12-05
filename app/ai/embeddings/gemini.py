from google import genai
from google.genai import types

from app.core.config import settings
from app.ai.embeddings.base import EmbeddingProvider


class GeminiEmbeddingProvider(EmbeddingProvider):

    def __init__(self):

        if not settings.GEMINI_API_KEY:
            raise ValueError("GEMINI_API_KEY is not configured")

        self.client = genai.Client(
            api_key=settings.GEMINI_API_KEY
        )

    @property
    def model_name(self) -> str:
        return settings.EMBEDDING_MODEL

    @property
    def dimensions(self) -> int:
        return settings.EMBEDDING_DIMENSIONS

    async def embed_texts(self, texts: list[str]) -> list[list[float]]:

        if not texts:
            return []

        # This function(embed_content) try to embed the incoming texts.
        response = await self.client.aio.models.embed_content(
            model=self.model_name,
            contents=texts,
            config=types.EmbedContentConfig(
                task_type="RETRIEVAL_DOCUMENT",
                output_dimensionality=self.dimensions
            )
        )

        if not response.embeddings:
            raise ValueError("Gemini returned no embeddings")

        embeddings = [
            [float(value) for value in item.values]
            for item in response.embeddings
        ]

        if len(embeddings) != len(texts):
            raise ValueError("Mismatch between input texts and embeddings")

        return embeddings