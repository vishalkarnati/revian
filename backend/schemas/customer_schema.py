from pydantic import BaseModel, EmailStr


class CustomerResponse(BaseModel):

    customer_id: int
    customer_name: str
    email: EmailStr | None = None
    industry: str | None = None
    country: str | None = None

    model_config = {
        "from_attributes": True
    }