import uuid

from sqlalchemy.orm import Session

from app.features.conversations.models.conversation import Conversation


def create_conversation(db: Session) -> Conversation:

    conversation = Conversation( conversation_id=uuid.uuid4() )

    db.add(conversation)
    db.commit()
    db.refresh(conversation)

    return conversation