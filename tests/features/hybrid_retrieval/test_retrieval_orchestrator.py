import pytest

from app.features.hybrid_retrieval.services.retrieval_orchestrator_service import (
    RetrievalOrchestratorService
)


@pytest.mark.asyncio
async def test_sql_retrieval(db_session):

    service = RetrievalOrchestratorService()

    result = await service.retrieve(
        question="Show me the name of customer with id 12",
        provider="gemini",
        db=db_session
    )

    print(result)

    assert result["retrieval_type"].value == "sql"
    assert result["answer"]


@pytest.mark.asyncio
async def test_rag_retrieval(db_session):

    service = RetrievalOrchestratorService()

    result = await service.retrieve(
        question="What are the skills required for JPMC in three words",
        provider="gemini",
        db=db_session
    )

    print(result)

    assert result["retrieval_type"].value == "rag"
    assert result["answer"]


@pytest.mark.asyncio
async def test_hybrid_retrieval(db_session):

    service = RetrievalOrchestratorService()

    result = await service.retrieve(
        question=(
            "Show me the name of customer with id 12 "
            "What are the skills required for JPMC in three words"
        ),
        provider="gemini",
        db=db_session
    )

    print(result)

    assert result["retrieval_type"].value == "hybrid"
    assert result["sql_results"] is not None
    assert result["rag_results"] is not None
    assert result["answer"]


@pytest.mark.asyncio
async def test_none_retrieval(db_session):

    service = RetrievalOrchestratorService()

    result = await service.retrieve(
        question="Hello, how are you?",
        provider="gemini",
        db=db_session
    )

    print(result)

    assert result["retrieval_type"].value == "none"
    assert result["answer"]