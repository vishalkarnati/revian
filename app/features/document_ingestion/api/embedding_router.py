from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.providers.embeddings.embedding_service import EmbeddingService
from app.features.document_ingestion.services.embedding_processor_service import (
    EmbeddingProcessorService
)
from app.features.document_ingestion.schemas.embedding_schema import EmbeddingGenerationResponse


router = APIRouter(
    prefix="/api/v1/embeddings",
    tags=["Embeddings"]
)


@router.post(
    "/generate",
    response_model=EmbeddingGenerationResponse
)
async def generate_embeddings(
    batch_size: int = 100,
    db: Session = Depends(get_db)
):

    try:
        processor = EmbeddingProcessorService()

        processed_chunks = await processor.process_unembedded_chunks(
            db=db,
            batch_size=batch_size
        )

        embedding_service = EmbeddingService()

        return EmbeddingGenerationResponse(
            message="Embedding generation completed successfully",
            processed_chunks=processed_chunks,
            model_name=embedding_service.model_name,
            dimensions=embedding_service.dimensions
        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Embedding generation failed: {str(e)}"
        )