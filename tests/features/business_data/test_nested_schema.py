from app.core.database import SessionLocal
from app.features.business_data.services.customer_service import get_customer_with_subscriptions
from app.features.business_data.schemas.customer_schema import CustomerDetailResponse

db = SessionLocal()

try:
    customer = get_customer_with_subscriptions(db, 11)

    if customer:
        response = CustomerDetailResponse.model_validate(customer)

        print("\n========== CUSTOMER DETAIL JSON ==========\n")
        print(response.model_dump_json(indent=4))

    else:
        print("Customer not found.")

finally:
    db.close()