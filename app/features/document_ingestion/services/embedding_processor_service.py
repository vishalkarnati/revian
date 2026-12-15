from sqlalchemy.orm import Session

from app.providers.embeddings.embedding_service import EmbeddingService
from app.features.document_ingestion.services.embedding_chunk_service import EmbeddingChunkService
from app.features.document_ingestion.models.document_embedding import DocumentEmbedding


class EmbeddingProcessorService:

    def __init__(self):

        self.embedding_service = EmbeddingService()

        self.chunk_service = EmbeddingChunkService()

    async def process_unembedded_chunks( self, db: Session, batch_size: int = 100 ) -> int:

        # Step 1: Retrieve unprocessed chunks
        chunks = self.chunk_service.get_unprocessed_chunks(
            db=db,
            batch_size=batch_size
        )

        if not chunks:
            return 0

        # Step 2: Extract text from chunks
        texts = [
            chunk["chunk_text"]
            for chunk in chunks
        ]

        # Step 3: Generate embeddings
        embeddings = await self.embedding_service.generate_embeddings( texts )

        # Step 4: Store embeddings in PostgreSQL
        try:

            for chunk, embedding in zip(chunks, embeddings):

                document_embedding = DocumentEmbedding(
                    chunk_id=chunk["chunk_id"],
                    embedding=embedding,
                    model_name=self.embedding_service.model_name,
                    dimensions=self.embedding_service.dimensions
                )

                db.add(document_embedding)

            # Step 5: Commit transaction
            db.commit()

            return len(chunks)

        except Exception:

            db.rollback()

            raise