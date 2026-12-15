from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.features.semantic_search.schemas.semantic_search_schema import SemanticSearchResponse
from app.features.semantic_search.services.semantic_search_service import SemanticSearchService

router = APIRouter(
    prefix="/api/v1/search",
    tags=["Semantic Search"]
)


@router.post(
    "/semantic",
    response_model=SemanticSearchResponse
)
async def semantic_search(
    query: str = Query(..., min_length=2),
    top_k: int = Query(default=5, ge=1, le=20),
    db: Session = Depends(get_db)
):
    try:
        search_service = SemanticSearchService()

        results = await search_service.search(
            db=db,
            query=query,
            top_k=top_k
        )

        return SemanticSearchResponse(
            query=query,
            total_results=len(results),
            results=results
        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Semantic search failed: {str(e)}"
        )