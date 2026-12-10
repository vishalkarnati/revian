from sqlalchemy import Column, BigInteger, String, TIMESTAMP
from sqlalchemy.dialects.postgresql import UUID, ARRAY
from sqlalchemy.sql import func

from app.core.database import Base


class ConversationContext(Base):

    __tablename__ = "conversation_contexts"

    conversation_id = Column(
        UUID(as_uuid=True),
        primary_key=True
    )

    active_customer_id = Column(
        BigInteger,
        nullable=True
    )

    active_customer_name = Column(
        String(255),
        nullable=True
    )

    active_document_ids = Column(
        ARRAY(BigInteger),
        nullable=True
    )

    updated_at = Column(
        TIMESTAMP,
        server_default=func.now(),
        onupdate=func.now()
    )