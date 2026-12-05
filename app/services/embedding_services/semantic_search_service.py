from sqlalchemy.orm import Session

from app.services.embedding_services.embedding_service import EmbeddingService
from app.services.embedding_services.vector_search_service import VectorSearchService


class SemanticSearchService:

    def __init__(self):
        self.embedding_service = EmbeddingService()

    async def search(
        self,
        db: Session,
        query: str,
        top_k: int = 5
    ):

        # Step 1: Generate embedding for the user's question
        query_embeddings = await self.embedding_service.generate_embeddings(
            [query],
            task_type="RETRIEVAL_QUERY"
        )

        query_embedding = query_embeddings[0]

        # Step 2: Search for similar document chunks
        results = VectorSearchService.search_similar_chunks(
            db=db,
            query_embedding=query_embedding,
            top_k=top_k
        )

        return results