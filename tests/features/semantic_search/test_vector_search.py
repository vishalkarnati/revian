import pytest

from app.core.database import SessionLocal
from app.features.semantic_search.services.vector_search_service import VectorSearchService
from app.providers.embeddings.embedding_service import EmbeddingService


@pytest.mark.asyncio
async def test_vector_search():

    db = SessionLocal()

    try:
        # STEP 1: Generate an actual query embedding
        embedding_service = EmbeddingService()

        query_embeddings = await embedding_service.generate_embeddings(
            ["What are the payment terms?"],
            task_type="RETRIEVAL_QUERY"
        )

        query_embedding = query_embeddings[0]

        # STEP 2: Search without document filtering
        all_results = VectorSearchService.search_similar_chunks(
            db=db,
            query_embedding=query_embedding,
            top_k=5
        )

        print("\nALL DOCUMENT RESULTS:")
        for result in all_results:
            print(result["document_id"], result["document_name"])

        # STEP 3: Search with document filtering
        valid_document_ids = [8, 9]
        filtered_results = VectorSearchService.search_similar_chunks(
            db=db,
            query_embedding=query_embedding,
            top_k=5,
            document_ids=valid_document_ids
        )

        print("\nFILTERED DOCUMENT RESULTS:")
        for result in filtered_results:
            print(result["document_id"], result["document_name"])

            assert result["document_id"] in valid_document_ids

        # STEP 4: Test empty document filtering
        empty_results = VectorSearchService.search_similar_chunks(
            db=db,
            query_embedding=query_embedding,
            document_ids=[]
        )

        print("\nEMPTY FILTER RESULTS:")
        print(empty_results)

        assert empty_results == []

    finally:
        db.close()