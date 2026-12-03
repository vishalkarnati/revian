from sqlalchemy import Column, BigInteger, String, Text, Numeric, Boolean, TIMESTAMP
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship

from backend.core.database import Base


class Product(Base):
    __tablename__ = "products"

    product_id = Column(BigInteger, primary_key=True, index=True)
    product_name = Column(String(255), nullable=False)
    description = Column(Text)
    category = Column(String(100))
    base_price = Column(Numeric(12, 2), nullable=False)
    billing_frequency = Column(String(50))
    is_active = Column(Boolean, default=True)
    created_at = Column(TIMESTAMP, server_default=func.now())

    subscriptions = relationship("Subscription", back_populates="product")