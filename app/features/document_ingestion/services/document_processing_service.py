from sqlalchemy.orm import Session

from app.features.document_ingestion.services.document_extraction_service import (
    DocumentExtractionService
)

from app.features.document_ingestion.services.document_chunking_service import (
    DocumentChunkingService
)

from app.features.document_ingestion.services.document_chunk_service import (
    DocumentChunkService
)


class DocumentProcessingService:

    @staticmethod
    def process_document(
        db: Session,
        document_id: int,
        file_path: str
    ):

        # STEP 1: Extract document content
        extracted_content = (
            DocumentExtractionService.extract_document(file_path)
        )

        # STEP 2: Generate chunks
        chunks = DocumentChunkingService.chunk_document(
            extracted_content
        )

        # STEP 3: Store chunks in PostgreSQL
        stored_count = DocumentChunkService.save_chunks(
            db=db,
            document_id=document_id,
            chunks=chunks
        )

        return {
            "document_id": document_id,
            "extracted_sections": len(extracted_content),
            "total_chunks": stored_count,
            "status": "processed successfully"
        }