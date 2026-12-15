from app.core.database import SessionLocal
from app.features.business_data.services.customer_service import get_customer_by_id

db = SessionLocal()

try:
    customer_id = 11

    customer = get_customer_by_id(db, customer_id)

    if customer:
        print("\n========== CUSTOMER DETAILS ==========")
        print(f"Customer ID   : {customer.customer_id}")
        print(f"Customer Name : {customer.customer_name}")
        print(f"Email         : {customer.email}")

        print("\n========== SUBSCRIPTIONS ==========")

        for subscription in customer.subscriptions:
            print(f"Subscription ID : {subscription.subscription_id}")
            print(f"Product ID      : {subscription.product_id}")
            print(f"Amount          : {subscription.subscription_amount}")
            print(f"Billing         : {subscription.billing_frequency}")
            print(f"Status          : {subscription.status}")
            print("-" * 40)

    else:
        print("Customer not found.")

finally:
    db.close()