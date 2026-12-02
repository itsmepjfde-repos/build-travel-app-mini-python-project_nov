"""Customer validation and business operations."""

import re
from typing import Dict, List, Optional

import mysql.connector

from travelapp.core.exceptions import DuplicateCustomerError
from travelapp.db.connection import connection_scope, transaction_scope
from travelapp.repositories import customers as customer_repository


def register_customer(
    name: Optional[str] = None, email: Optional[str] = None
) -> Dict[str, object]:
    """Validate and create a customer, prompting for omitted values."""
    if name is None:
        name = input("Customer name: ")
    if email is None:
        email = input("Email address: ")
    name = name.strip()
    email = email.strip()
    if not name:
        raise ValueError("Customer name cannot be empty.")
    if not re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", email):
        raise ValueError("Please enter a valid email address.")

    try:
        with transaction_scope() as connection:
            if customer_repository.get_by_email(connection, email) is not None:
                raise DuplicateCustomerError(
                    "That email address is already registered."
                )
            customer_id = customer_repository.next_id(connection)
            return customer_repository.insert(
                connection, customer_id, name, email
            )
    except mysql.connector.IntegrityError as error:
        if error.errno == 1062:
            raise DuplicateCustomerError(
                "That email address is already registered."
            ) from error
        raise


def get_customer(customer_id: Optional[str] = None) -> Optional[Dict[str, object]]:
    """Find a customer by ID, prompting when the ID is omitted."""
    if customer_id is None:
        customer_id = input("Customer ID: ")
    with connection_scope() as connection:
        return customer_repository.get_by_id(connection, customer_id)


def list_customers() -> List[Dict[str, object]]:
    """Return all customers."""
    with connection_scope() as connection:
        return customer_repository.list_all(connection)
