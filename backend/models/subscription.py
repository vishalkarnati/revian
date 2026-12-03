from sqlalchemy import Column, BigInteger, String, Date, Numeric, TIMESTAMP, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship

from backend.core.database import Base


class Subscription(Base):
    __tablename__ = "subscriptions"

    subscription_id = Column(BigInteger, primary_key = True, index = True)

    customer_id = Column(
        BigInteger,
        ForeignKey("customers.customer_id"),
        nullable = False
    )

    product_id = Column(BigInteger, ForeignKey("products.product_id"))

    start_date = Column(Date, nullable = False)
    end_date = Column(Date)

    subscription_amount = Column(Numeric(12, 2), nullable = False)
    billing_frequency = Column(String(50), nullable = False)
    status = Column(String(50))

    created_at = Column(TIMESTAMP, server_default = func.now())

    customer = relationship("Customer", back_populates="subscriptions")
    product = relationship("Product", back_populates="subscriptions")   