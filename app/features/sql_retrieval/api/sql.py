from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db

from app.features.sql_retrieval.schemas.sql import SQLRequest, SQLResponse

from app.features.sql_retrieval.services.sql_retrieval_service import retrieve_sql_data


router = APIRouter(
    prefix="/sql",
    tags=["SQL Retrieval"]
)


@router.post("/ask", response_model=SQLResponse)
async def ask_sql_question(
    request: SQLRequest,
    db: Session = Depends(get_db)
):
    try:
        response = await retrieve_sql_data(
            question=request.question,
            provider=request.provider,
            db=db,
            max_rows=request.max_rows
        )
        return response

    except ValueError as e:

        raise HTTPException(
            status_code=400,
            detail=str(e)
        )

    except RuntimeError:

        raise HTTPException(
            status_code=500,
            detail="SQL query execution failed."
        )