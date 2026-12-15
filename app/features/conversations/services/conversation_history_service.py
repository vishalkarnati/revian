from uuid import UUID

from sqlalchemy.orm import Session

from app.features.conversations.models.conversation_message import ConversationMessage


class ConversationHistoryService:

    @staticmethod
    def save_message(
        db: Session,
        conversation_id: UUID,
        role: str,
        message: str
    ):

        if role not in ["user", "assistant"]:
            raise ValueError("Invalid message role")

        conversation_message = ConversationMessage(
            conversation_id=conversation_id,
            role=role,
            message=message
        )

        try:
            db.add(conversation_message)
            db.commit()
            db.refresh(conversation_message)

            return conversation_message

        except Exception:
            db.rollback()
            raise

    @staticmethod
    def get_conversation_history( db: Session, conversation_id: UUID ):

        messages = (
            db.query(ConversationMessage)
            .filter(
                ConversationMessage.conversation_id == conversation_id
            )
            .order_by(ConversationMessage.created_at.asc(),
                      ConversationMessage.message_id.asc())
            .all()
        )

        return messages