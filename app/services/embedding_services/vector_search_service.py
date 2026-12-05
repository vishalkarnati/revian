from sqlalchemy import text
from sqlalchemy.orm import Session

from app.core.config import settings


class VectorSearchService:

    @staticmethod
    def search_similar_chunks(
        db: Session,
        query_embedding: list[float],
        top_k: int = 5
    ):

        # This is the actual query which returns the similar chunks.
        query = text("""
            SELECT
                dc.chunk_id,
                dc.document_id,
                d.document_name,
                dc.chunk_index,
                dc.chunk_text,
                dc.page_number,
                de.model_name,
                de.dimensions,
                de.embedding <=> CAST(:query_embedding AS vector) AS distance

            FROM document_embeddings de

            JOIN document_chunks dc
                ON dc.chunk_id = de.chunk_id
            
            JOIN documents d
                ON d.document_id = dc.document_id

            WHERE
                de.model_name = :model_name
                AND de.dimensions = :dimensions

            ORDER BY distance ASC

            LIMIT :top_k
        """)

        result = db.execute(
            query,
            {
                "query_embedding": str(query_embedding),
                "model_name": settings.EMBEDDING_MODEL,
                "dimensions": settings.EMBEDDING_DIMENSIONS,
                "top_k": top_k
            }
        )

        return [
            dict(row._mapping)
            for row in result
        ]