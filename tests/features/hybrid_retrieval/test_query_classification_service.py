import pytest

from app.core.database import get_db
from app.features.hybrid_retrieval.services.query_classification_service import classify_query
from app.features.hybrid_retrieval.schemas.query_classification import RetrievalType, RetrievalScope


@pytest.mark.asyncio
async def test_query_classification():

    db = next(get_db())

    test_questions = [
        {
            "question": "What is the total revenue generated?",
            "expected_type": RetrievalType.SQL
        },
        {
            "question": "What are the payment terms in the contract?",
            "expected_type": RetrievalType.RAG
        },
        {
            "question": "Show the outstanding invoice amount and explain the payment terms.",
            "expected_type": RetrievalType.HYBRID
        },
        {
            "question": "Explain what revenue intelligence means.",
            "expected_type": RetrievalType.NONE
        }
    ]

    try:
        for test_case in test_questions:

            result = await classify_query(
                question=test_case["question"],
                provider="gemini",
                db=db,
                conversation_id=None
            )

            print("\nQUESTION:", test_case["question"])
            print("CLASSIFICATION:", result.model_dump())

            assert result.retrieval_type == test_case["expected_type"]

    finally:
        db.close()