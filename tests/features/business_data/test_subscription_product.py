from app.core.database import SessionLocal
from app.features.business_data.models.subscription import Subscription

db = SessionLocal()

try:
    subscriptions = db.query(Subscription).all()

    for subscription in subscriptions:
        print("\n----------------------------")
        print(f"Subscription ID : {subscription.subscription_id}")
        print(f"Customer ID     : {subscription.customer_id}")
        print(f"Product Name    : {subscription.product.product_name}")
        print(f"Product Price   : {subscription.product.base_price}")
        print(f"Subscription Amt: {subscription.subscription_amount}")

finally:
    db.close()