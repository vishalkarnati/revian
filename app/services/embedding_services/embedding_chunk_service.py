from sqlalchemy import text
from sqlalchemy.orm import Session

from app.core.config import settings


class EmbeddingChunkService:

    @staticmethod
    def get_unprocessed_chunks(
        db: Session,
        batch_size: int = 100
    ):

        query = text("""
            SELECT
                dc.chunk_id,
                dc.document_id,
                dc.chunk_index,
                dc.chunk_text,
                dc.page_number,
                dc.token_count

            FROM document_chunks dc

            WHERE NOT EXISTS (
            
                SELECT 1
                FROM document_embeddings de

                WHERE de.chunk_id = dc.chunk_id
                AND de.model_name = :model_name
            )

            ORDER BY
                dc.document_id,
                dc.chunk_index

            LIMIT :batch_size
        """)

        result = db.execute(
            query,
            {
                "model_name": settings.EMBEDDING_MODEL,
                "batch_size": batch_size
            }
        )

        return [
            dict(row._mapping)
            for row in result
        ]