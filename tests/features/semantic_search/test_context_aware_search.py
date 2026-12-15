import pytest

from sqlalchemy import text

from app.core.database import SessionLocal
from app.features.semantic_search.services.semantic_search_service import SemanticSearchService


@pytest.mark.asyncio
async def test_context_aware_semantic_search():

    db = SessionLocal()

    try:
        # STEP 1: Get a conversation with active document IDs

        result = db.execute(text("""
            SELECT conversation_id, active_document_ids
            FROM conversation_contexts
            WHERE active_document_ids IS NOT NULL
              AND cardinality(active_document_ids) > 0
            LIMIT 1
        """))

        context = result.fetchone()

        assert context is not None, (
            "No conversation context found with active document IDs. "
            "Populate conversation context before running this test."
        )

        conversation_id = context.conversation_id
        document_ids = context.active_document_ids

        print("\nACTIVE DOCUMENT IDS:", document_ids)

        # STEP 2: Perform semantic search using conversation ID only

        semantic_service = SemanticSearchService()

        results = await semantic_service.search(
            db=db,
            query="What are the payment terms?",
            top_k=5,
            conversation_id=conversation_id
        )

        # STEP 3: Verify that results belong only to active documents

        print("\nCONTEXT-AWARE SEARCH RESULTS:")

        for item in results:
            print(
                item["document_id"],
                item["document_name"]
            )

        assert all(
            item["document_id"] in document_ids
            for item in results
        )

        print("\nContext-aware semantic search passed!")

    finally:
        db.close()