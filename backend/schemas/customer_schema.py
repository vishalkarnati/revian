from pydantic import BaseModel, ConfigDict, EmailStr, Field

from backend.schemas.subscription_schema import SubscriptionResponse


class CustomerResponse(BaseModel):

    customer_id: int
    customer_name: str
    email: EmailStr | None = None
    industry: str | None = None
    country: str | None = None

    model_config = ConfigDict(from_attributes=True)

class CustomerDetailResponse(CustomerResponse):
    subscriptions: list[SubscriptionResponse] = Field(default_factory=list)