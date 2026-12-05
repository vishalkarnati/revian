from app.services.llm_providers_services.factory import get_llm_provider


# Test Ollama provider
ollama = get_llm_provider("ollama")

print("Ollama Provider:", type(ollama).__name__)


# Test Gemini provider
gemini = get_llm_provider("gemini")

print("Gemini Provider:", type(gemini).__name__)