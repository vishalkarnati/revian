from sqlalchemy.orm import Session

from backend.models.customer import Customer


def get_customer_by_id(db: Session, customer_id: int):
    return db.query(Customer).filter(
        Customer.customer_id == customer_id
    ).first()