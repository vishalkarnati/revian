from sqlalchemy import text, bindparam
from sqlalchemy.orm import Session

from app.core.config import settings


class VectorSearchService:

    @staticmethod
    def search_similar_chunks(
        db: Session,
        query_embedding: list[float],
        top_k: int = 5,
        document_ids: list[int] = None
    ):

        # STEP 1: Empty document scope means no results
        if document_ids is not None and not document_ids:
            return []

        # STEP 2: Build the SQL query
        sql_query = """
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
        """

        # STEP 3: Add document filtering when provided
        if document_ids is not None:
            sql_query += """
                AND dc.document_id IN :document_ids
            """

        sql_query += """
            ORDER BY distance ASC
            LIMIT :top_k
        """

        query = text(sql_query)

        # STEP 4: Configure expanding parameter
        if document_ids is not None:
            query = query.bindparams(
                bindparam("document_ids", expanding=True)
            )

        # STEP 5: Prepare parameters
        params = {
            "query_embedding": str(query_embedding),
            "model_name": settings.EMBEDDING_MODEL,
            "dimensions": settings.EMBEDDING_DIMENSIONS,
            "top_k": top_k
        }

        if document_ids is not None:
            params["document_ids"] = document_ids

        # STEP 6: Execute vector search
        result = db.execute(query, params)

        # STEP 7: Return matching chunks
        return [
            dict(row._mapping)
            for row in result
        ]