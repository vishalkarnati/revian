from sqlalchemy.orm import Session, joinedload

from app.features.business_data.models.customer import Customer
from app.features.business_data.models.subscription import Subscription

from app.features.business_data.schemas.customer_schema import CustomerCreate, CustomerUpdate


# Retrieve all customers
def get_all_customers(db: Session):
    return db.query(Customer).all()


# Retrieve customer by ID
def get_customer_by_id(db: Session, customer_id: int):
    return (
        db.query(Customer)
        .filter(Customer.customer_id == customer_id)
        .first()
    )


# Retrieve customer with subscriptions and products
def get_customer_with_subscriptions(db: Session, customer_id: int):
    return (
        db.query(Customer)
        .options(
            joinedload(Customer.subscriptions)
            .joinedload(Subscription.product)
        )
        .filter(Customer.customer_id == customer_id)
        .first()
    )


# Create customer
def create_customer(db: Session, customer_data: CustomerCreate):

    customer = Customer(**customer_data.model_dump())

    db.add(customer)
    db.commit()
    db.refresh(customer)

    return customer


# Update customer
def update_customer(
    db: Session,
    customer_id: int,
    customer_data: CustomerUpdate
):

    customer = get_customer_by_id(db, customer_id)

    if not customer:
        return None

    update_data = customer_data.model_dump(exclude_unset=True)

    if "customer_name" in update_data and update_data["customer_name"] is None:
        raise ValueError("Customer name cannot be null.")

    for key, value in update_data.items():
        setattr(customer, key, value)

    db.commit()
    db.refresh(customer)

    return customer


# Delete customer
def delete_customer(db: Session, customer_id: int):

    customer = get_customer_by_id(db, customer_id)

    if not customer:
        return False

    db.delete(customer)
    db.commit()

    return True