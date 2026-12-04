from sqlalchemy import Column, BigInteger, String, TIMESTAMP, Text
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship

from app.core.database import Base


class Document(Base):
    __tablename__ = "documents"

    document_id = Column(BigInteger, primary_key=True)
    customer_id = Column(BigInteger, nullable=False)
    contract_id = Column(BigInteger)
    invoice_id = Column(BigInteger)
    document_name = Column(String(255), nullable=False)
    document_type = Column(String(100))
    file_path = Column(Text, nullable=False)
    mime_type = Column(String(100))
    uploaded_at = Column(TIMESTAMP, server_default=func.now())