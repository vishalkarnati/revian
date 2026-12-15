import pytest

from app.core.database import get_db
from app.features.hybrid_retrieval.services.query_classification_service import classify_query
from app.features.hybrid_retrieval.schemas.query_classification import RetrievalType, RetrievalScope

# Use an existing conversation ID that has an active customer
CONVERSATION_ID = "27bc7a8a-5908-4dc3-8530-b4aae79d0135"


@pytest.mark.asyncio
async def test_context_aware_classification():

    db = next(get_db())

    try:
        result = await classify_query(
            question="What are the payment terms in their contract?",
            provider="gemini",
            db=db,
            conversation_id=CONVERSATION_ID
        )

        print("\nCLASSIFICATION:", result.model_dump())

        assert result.retrieval_type == RetrievalType.RAG
        assert result.scope == RetrievalScope.CURRENT_CUSTOMER
        assert result.requires_clarification is False

    finally:
        db.close()