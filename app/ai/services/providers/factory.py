from app.ai.services.providers.base import LLMProvider

from app.ai.services.providers.ollama_provider import OllamaProvider
from app.ai.services.providers.gemini_provider import GeminiProvider


def get_llm_provider(provider: str) -> LLMProvider:

    provider = provider.lower()

    if provider == "ollama":
        return OllamaProvider()

    elif provider == "gemini":
        return GeminiProvider()

    # Add more providers....

    else:
        raise ValueError(f"Unsupported LLM provider: {provider}")