from sqlalchemy import Column, BigInteger, String, TIMESTAMP
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship

from backend.core.database import Base


class Customer(Base):

    __tablename__ = "customers"

    customer_id = Column(BigInteger, primary_key=True, index=True)
    customer_name = Column(String(255), nullable=False)
    email = Column(String(255), unique=True)
    industry = Column(String(100))
    country = Column(String(100))
    created_at = Column(TIMESTAMP, server_default=func.now())

    subscriptions = relationship("Subscription", back_populates="customer")