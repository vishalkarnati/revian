from fastapi import APIRouter, Depends, HTTPException, Response, status
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.core.database import SessionLocal

from app.features.business_data.services.customer_service import (
    get_all_customers,
    get_customer_with_subscriptions,
    create_customer,
    update_customer,
    delete_customer
)

from app.features.business_data.schemas.customer_schema import (
    CustomerCreate,
    CustomerUpdate,
    CustomerResponse,
    CustomerDetailResponse
)


router = APIRouter(
    prefix="/customers",
    tags=["Customers"]
)


# Database dependency
def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


# GET: Retrieve all customers
@router.get("/", response_model=list[CustomerResponse])
def get_customers(db: Session = Depends(get_db)):

    return get_all_customers(db)


# GET: Retrieve customer by ID
@router.get("/{customer_id}", response_model=CustomerDetailResponse)
def get_customer(customer_id: int, db: Session = Depends(get_db)):

    customer = get_customer_with_subscriptions(db, customer_id)

    if not customer:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    return customer


# POST: Create customer
@router.post("/", response_model=CustomerResponse, status_code=status.HTTP_201_CREATED)
def add_customer(
    customer_data: CustomerCreate,
    db: Session = Depends(get_db)
):

    try:
        return create_customer(db, customer_data)

    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=409,
            detail="A customer with this email already exists."
        )


# PUT: Update customer
@router.put("/{customer_id}", response_model=CustomerResponse)
def edit_customer(
    customer_id: int,
    customer_data: CustomerCreate,
    db: Session = Depends(get_db)
):

    try:
        customer = update_customer(
            db,
            customer_id,
            CustomerUpdate(**customer_data.model_dump())
        )

        if not customer:
            raise HTTPException(
                status_code=404,
                detail="Customer not found"
            )

        return customer

    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=409,
            detail="A customer with this email already exists."
        )


# PATCH: Partially update customer
@router.patch("/{customer_id}", response_model=CustomerResponse)
def partially_update_customer(
    customer_id: int,
    customer_data: CustomerUpdate,
    db: Session = Depends(get_db)
):

    try:
        customer = update_customer(
            db,
            customer_id,
            customer_data
        )

        if not customer:
            raise HTTPException(
                status_code=404,
                detail="Customer not found"
            )

        return customer

    except ValueError as error:
        raise HTTPException(
            status_code=422,
            detail=str(error)
        )

    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=409,
            detail="A customer with this email already exists."
        )


# DELETE: Delete customer
@router.delete("/{customer_id}", status_code=status.HTTP_204_NO_CONTENT)
def remove_customer(
    customer_id: int,
    db: Session = Depends(get_db)
):

    deleted = delete_customer(db, customer_id)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    return Response(status_code=status.HTTP_204_NO_CONTENT)