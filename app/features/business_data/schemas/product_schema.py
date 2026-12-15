from datetime import date
from decimal import Decimal

from pydantic import BaseModel, ConfigDict


class ProductResponse(BaseModel):
    product_id: int
    product_name: str
    category: str | None = None
    base_price: Decimal
    billing_frequency: str | None = None
    is_active: bool

    model_config = ConfigDict(from_attributes=True)