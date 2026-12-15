from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.features.conversations.schemas.conversation import ConversationResponse
from app.features.conversations.services.conversation_service import create_conversation


router = APIRouter(
    prefix="/conversations",
    tags=["Conversations"]
)


@router.post("/", response_model=ConversationResponse)
def create_new_conversation(
    db: Session = Depends(get_db)
):

    conversation = create_conversation(db)

    return conversation