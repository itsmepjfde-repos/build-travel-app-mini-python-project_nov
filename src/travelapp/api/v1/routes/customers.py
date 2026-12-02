"""Customer HTTP endpoints."""

import re
from typing import Dict, List

from fastapi import APIRouter, HTTPException

from travelapp.core.exceptions import DuplicateCustomerError
from travelapp.schemas.customers import CustomerRegistration
from travelapp.services import customers as customer_service


router = APIRouter(prefix="/customers", tags=["customers"])


@router.get("")
def list_customers() -> List[Dict[str, object]]:
    return customer_service.list_customers()


@router.get("/{customer_id}")
def get_customer(customer_id: str) -> Dict[str, object]:
    if not re.fullmatch(r"[A-Za-z0-9]{4}", customer_id):
        raise HTTPException(
            status_code=400,
            detail="Customer ID must be exactly 4 alphanumeric characters.",
        )
    customer = customer_service.get_customer(customer_id)
    if customer is None:
        raise HTTPException(status_code=404, detail="Customer not found.")
    return customer


@router.post("", status_code=201)
def register_customer(request: CustomerRegistration) -> Dict[str, object]:
    name = request.name.strip()
    email = request.email.strip()
    if not name:
        raise HTTPException(status_code=400, detail="Customer name cannot be empty.")
    if not re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", email):
        raise HTTPException(
            status_code=400, detail="Please enter a valid email address."
        )
    try:
        return customer_service.register_customer(name=name, email=email)
    except DuplicateCustomerError:
        raise HTTPException(
            status_code=409, detail="That email address is already registered."
        ) from None
