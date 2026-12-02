"""Payment status and receipt operations."""

import logging
from typing import Dict, Optional

from travelapp.db.connection import connection_scope, transaction_scope
from travelapp.repositories import bookings as booking_repository


logger = logging.getLogger(__name__)


def get_booking(booking_id: str) -> Optional[Dict[str, object]]:
    """Find a booking by its ID."""
    with connection_scope() as connection:
        return booking_repository.get_by_id(connection, booking_id)


def calculate_total_amount(booking: Dict[str, object]) -> float:
    """Return a positive booking amount."""
    total = float(booking["amount"])
    if total <= 0:
        logger.error("Booking %s has an invalid amount", booking["booking_id"])
        raise ValueError("A booking amount must be greater than zero.")
    return total


def process_payment(booking_id: str) -> Optional[Dict[str, object]]:
    """Mark a pending booking as paid, atomically."""
    logger.info("Payment initiated for booking %s", booking_id)
    with transaction_scope() as connection:
        booking = booking_repository.lock_for_payment(connection, booking_id)
        if booking is None:
            logger.warning("Booking %s not found", booking_id)
            return None
        if booking["status"] == "paid":
            logger.warning("Booking %s has already been paid", booking_id)
            return None

        amount = calculate_total_amount(booking)
        booking_repository.mark_paid(connection, booking["booking_id"])

    logger.info("Payment completed successfully for %s", booking["booking_id"])
    return {
        "booking_id": booking["booking_id"],
        "customer_id": booking["customer_id"],
        "amount": amount,
        "status": "paid",
    }
