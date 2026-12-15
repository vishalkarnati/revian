from app.core.database import SessionLocal
from app.features.business_data.services.customer_service import get_customer_by_id
from app.features.business_data.schemas.customer_schema import CustomerResponse

db = SessionLocal()

try:
    customer = get_customer_by_id(db, 11)

    if customer:

        customer_response = CustomerResponse.model_validate(customer)

        print("\n========== PYDANTIC RESPONSE ==========\n")

        print(customer_response.model_dump_json(indent=4))

    else:
        print("Customer not found.")

finally:
    db.close()