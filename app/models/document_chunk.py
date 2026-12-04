from sqlalchemy import (Column,BigInteger, Integer, Text, TIMESTAMP, ForeignKey, UniqueConstraint)
from sqlalchemy.sql import func

from app.core.database import Base


class DocumentChunk(Base):

    __tablename__ = "document_chunks"

    chunk_id = Column(BigInteger, primary_key=True, index=True)

    document_id = Column(
        BigInteger,
        ForeignKey("documents.document_id", ondelete="CASCADE"),
        nullable=False
    )

    chunk_index = Column(Integer, nullable=False)

    chunk_text = Column(Text, nullable=False)

    page_number = Column(Integer)

    token_count = Column(Integer)

    created_at = Column(
        TIMESTAMP,
        server_default=func.now()
    )

    __table_args__ = (
        UniqueConstraint(
            "document_id",
            "chunk_index",
            name="uq_document_chunk"
        ),
    )