from fastapi import APIRouter, HTTPException
from app.schemas.ai_schema import AIChatRequest, AIChatResponse
from app.services.llm_providers_services.factory import get_llm_provider

router = APIRouter(
    prefix="/ai",
    tags=["AI"]
)


@router.post("/chat", response_model=AIChatResponse)
async def chat_with_ai(request: AIChatRequest):

    try:
        # Get the selected LLM provider
        llm_provider = get_llm_provider(request.provider)

        # Generate response using the selected provider
        response = await llm_provider.generate(request.prompt)

        return AIChatResponse(
            response=response,
            model=llm_provider.MODEL_NAME
        )

    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )

    except Exception:
        raise HTTPException(
            status_code=502,
            detail="The selected AI provider failed to generate a response."
        )