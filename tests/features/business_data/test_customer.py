from app.core.database import SessionLocal
from app.features.business_data.services.customer_service import get_customer_by_id

db = SessionLocal()

try:
    customer_id = 11

    customer = get_customer_by_id(db, customer_id)

    if customer:
        print("\n========== CUSTOMER DETAILS ==========\n")
        print(f"Customer ID   : {customer.customer_id}")
        print(f"Customer Name : {customer.customer_name}")
        print(f"Email         : {customer.email}")
        print(f"Industry      : {customer.industry}")
        print(f"Country       : {customer.country}")
    else:
        print(f"No customer found with ID: {customer_id}")

finally:
    db.close()