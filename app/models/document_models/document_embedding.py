from sqlalchemy import ( Column, BigInteger, String, Integer, TIMESTAMP, ForeignKey, UniqueConstraint, CheckConstraint, Index)
from sqlalchemy.sql import func
from pgvector.sqlalchemy import Vector

from app.core.database import Base


class DocumentEmbedding(Base):

    __tablename__ = "document_embeddings"

    embedding_id = Column(BigInteger, primary_key=True, index=True)

    chunk_id = Column(
        BigInteger,
        ForeignKey( "document_chunks.chunk_id", ondelete="CASCADE", name="fk_embedding_chunk" ),
        nullable=False
    )

    embedding = Column(Vector(), nullable=False)

    model_name = Column(String(150), nullable=False)

    dimensions = Column(Integer, nullable=False)

    created_at = Column( TIMESTAMP, server_default=func.now() )

    __table_args__ = (
        UniqueConstraint( "chunk_id", "model_name", name="uq_chunk_model" ),

        CheckConstraint( "dimensions > 0", name="chk_embedding_dimensions" ),

        Index( "idx_embeddings_model_dimensions", "model_name", "dimensions" )
    )