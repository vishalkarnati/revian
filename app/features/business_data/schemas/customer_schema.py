from pydantic import BaseModel, EmailStr, ConfigDict, Field

from app.features.business_data.schemas.subscription_schema import SubscriptionResponse


# Used when creating a customer
class CustomerCreate(BaseModel):
    customer_name: str = Field(min_length=2, max_length=255)
    email: EmailStr | None = None
    industry: str | None = None
    country: str | None = None


# Used when updating a customer
class CustomerUpdate(BaseModel):
    customer_name: str | None = Field(default=None, min_length=2, max_length=255)
    email: EmailStr | None = None
    industry: str | None = None
    country: str | None = None


# Basic customer response
class CustomerResponse(BaseModel):
    customer_id: int
    customer_name: str
    email: EmailStr | None = None
    industry: str | None = None
    country: str | None = None

    model_config = ConfigDict(from_attributes=True)


# Detailed customer response
class CustomerDetailResponse(CustomerResponse):
    subscriptions: list[SubscriptionResponse] = Field(default_factory=list)