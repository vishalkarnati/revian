from sqlalchemy.orm import Session

from app.features.document_ingestion.models.document_chunk import DocumentChunk


class DocumentChunkService:

    @staticmethod
    def save_chunks( db: Session, document_id: int, chunks: list[dict] ) -> int:

        if not chunks:
            raise ValueError("No document chunks available to store")

        try:
            # Remove previously generated chunks for this document.
            # Related embeddings will also be deleted through
            # the database's ON DELETE CASCADE constraint.
            db.query(DocumentChunk).filter(
                DocumentChunk.document_id == document_id
            ).delete(synchronize_session=False)

            # Prepare SQLAlchemy objects
            chunk_records = []

            for chunk in chunks:

                chunk_record = DocumentChunk(
                    document_id=document_id,
                    chunk_index=chunk["chunk_index"],
                    chunk_text=chunk["chunk_text"],
                    page_number=chunk.get("page_number"),
                    token_count=chunk["token_count"]
                )

                chunk_records.append(chunk_record)

            # Insert all chunks
            db.add_all(chunk_records)

            # Save changes
            db.commit()

            return len(chunk_records)

        except Exception:
            db.rollback()
            raise