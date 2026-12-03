from sqlalchemy.orm import Session, joinedload

from backend.models.customer import Customer
from backend.models.subscription import Subscription


def get_all_customers(db: Session):
    return db.query(Customer).all()


def get_customer_by_id(db: Session, customer_id: int):
    return db.query(Customer).filter(
        Customer.customer_id == customer_id
    ).first()


def get_customer_with_subscriptions(db: Session, customer_id: int):

    customer = (
        db.query(Customer)
        .options(
            joinedload(Customer.subscriptions)
            .joinedload(Subscription.product)
        )
        .filter(Customer.customer_id == customer_id)
        .first()
    )

    return customer