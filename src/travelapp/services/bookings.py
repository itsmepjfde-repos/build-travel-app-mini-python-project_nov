"""Booking queries exposed to the application."""

from typing import Dict, List

from travelapp.db.connection import connection_scope
from travelapp.repositories import bookings as booking_repository


def list_bookings() -> List[Dict[str, object]]:
    """Return all bookings."""
    with connection_scope() as connection:
        return booking_repository.list_all(connection)
