from app.core.database import SessionLocal
from app.features.business_data.services.customer_service import get_customer_with_subscriptions


db = SessionLocal()

try:
    customer_id = 11

    customer = get_customer_with_subscriptions(db, customer_id)

    if customer:

        print("\n========== CUSTOMER DETAILS ==========")

        print(f"Customer ID   : {customer.customer_id}")
        print(f"Customer Name : {customer.customer_name}")
        print(f"Email         : {customer.email}")
        print(f"Industry      : {customer.industry}")
        print(f"Country       : {customer.country}")

        print("\n========== SUBSCRIPTIONS ==========")

        for subscription in customer.subscriptions:

            print("-" * 50)

            print(f"Subscription ID : {subscription.subscription_id}")
            print(f"Product Name    : {subscription.product.product_name}")
            print(f"Category        : {subscription.product.category}")
            print(f"Base Price      : {subscription.product.base_price}")
            print(f"Subscription Amt: {subscription.subscription_amount}")
            print(f"Billing         : {subscription.billing_frequency}")
            print(f"Status          : {subscription.status}")

    else:
        print("Customer not found.")

finally:
    db.close()