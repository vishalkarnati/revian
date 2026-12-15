from app.features.hybrid_retrieval.schemas.query_classification import (
    QueryClassification,
    RetrievalType,
    RetrievalScope
)


def test_query_classification_schema():

    classification = QueryClassification(
        retrieval_type=RetrievalType.RAG,
        scope=RetrievalScope.CURRENT_CUSTOMER,
        requires_customer_resolution=False,
        requires_clarification=False,
        reason="The query requires customer-specific document retrieval."
    )

    assert classification.retrieval_type == RetrievalType.RAG

    assert classification.scope == RetrievalScope.CURRENT_CUSTOMER

    assert classification.requires_customer_resolution is False

    print(classification.model_dump())