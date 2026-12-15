from uuid import UUID

from sqlalchemy.orm import Session

from app.features.conversations.services.conversation_context_service import ConversationContextService
from app.providers.embeddings.embedding_service import EmbeddingService
from app.features.semantic_search.services.vector_search_service import VectorSearchService


class SemanticSearchService:

    def __init__(self):
        self.embedding_service = EmbeddingService()

    async def search(
        self,
        db: Session,
        query: str,
        top_k: int = 5,
        conversation_id: UUID = None
    ):

        # STEP 1: Get active document IDs from conversation context

        document_ids = None

        if conversation_id:

            context = ConversationContextService.get_context(
                db=db,
                conversation_id=conversation_id
            )

            if context:
                document_ids = context.active_document_ids or []


        # STEP 2: Generate query embedding

        query_embeddings = await self.embedding_service.generate_embeddings(
            [query],
            task_type="RETRIEVAL_QUERY"
        )

        query_embedding = query_embeddings[0]


        # STEP 3: Perform document-filtered vector search

        results = VectorSearchService.search_similar_chunks(
            db=db,
            query_embedding=query_embedding,
            top_k=top_k,
            document_ids=document_ids
        )

        return results