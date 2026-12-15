from datetime import date
from decimal import Decimal

from pydantic import BaseModel, ConfigDict

from app.features.business_data.schemas.product_schema import ProductResponse


class SubscriptionResponse(BaseModel):
    subscription_id: int
    start_date: date
    end_date: date | None = None
    subscription_amount: Decimal
    billing_frequency: str
    status: str | None = None

    product: ProductResponse

    model_config = ConfigDict(from_attributes=True)