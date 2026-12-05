from app.services.llm_providers_services.base import LLMProvider

from app.services.llm_providers_services.ollama_provider import OllamaProvider
from app.services.llm_providers_services.gemini_provider import GeminiProvider


def get_llm_provider(provider: str) -> LLMProvider:

    provider = provider.lower()

    if provider == "ollama":
        return OllamaProvider()

    elif provider == "gemini":
        return GeminiProvider()

    # Add more providers....

    else:
        raise ValueError(f"Unsupported LLM provider: {provider}")