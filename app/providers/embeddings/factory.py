from app.core.config import settings

from app.providers.embeddings.base import EmbeddingProvider
from app.providers.embeddings.gemini import GeminiEmbeddingProvider


class EmbeddingProviderFactory:

    @staticmethod
    def create_provider() -> EmbeddingProvider:

        provider_name = settings.EMBEDDING_PROVIDER.lower()

        if provider_name == "gemini":
            return GeminiEmbeddingProvider()

        raise ValueError(
            f"Unsupported embedding provider: {provider_name}"
        )