from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db

from app.schemas.rag import RAGRequest, RAGResponse

from app.services.rag_services.rag_service import RAGService


router = APIRouter(
    prefix="/rag",
    tags=["RAG"]
)

rag_service = RAGService()


@router.post("/ask", response_model=RAGResponse)
async def ask_question(
    request: RAGRequest,
    db: Session = Depends(get_db)
):

    try:

        response = await rag_service.ask(
            db=db,
            question=request.question,
            provider=request.provider,
            top_k=request.top_k
        )

        return response

    except ValueError as e:

        raise HTTPException(
            status_code=400,
            detail=str(e)
        )