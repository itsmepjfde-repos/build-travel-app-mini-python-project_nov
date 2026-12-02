"""Flight search and booking operations."""

import logging
from typing import Dict, List, Optional

from travelapp.db.connection import connection_scope, transaction_scope
from travelapp.repositories import bookings as booking_repository
from travelapp.repositories import customers as customer_repository
from travelapp.repositories import flights as flight_repository


logger = logging.getLogger(__name__)


def get_all_flights() -> List[Dict[str, object]]:
    """Return all flights."""
    with connection_scope() as connection:
        return flight_repository.list_all(connection)


def search_flights(source: str, destination: str) -> List[Dict[str, object]]:
    """Find flights on a route, ignoring letter case."""
    logger.info("Searching flights from %s to %s", source, destination)
    with connection_scope() as connection:
        matches = flight_repository.search(connection, source, destination)
    logger.debug("Found %s matching flights", len(matches))
    return matches


def get_flight_by_id(flight_id: str) -> Optional[Dict[str, object]]:
    """Find a flight by its ID."""
    with connection_scope() as connection:
        flight = flight_repository.get_by_id(connection, flight_id)
    if flight is None:
        logger.warning("Flight %s not found", flight_id)
    else:
        logger.info("Flight %s found", flight["flight_id"])
    return flight


def book_flight(
    customer_id: str, flight_id: str
) -> Optional[Dict[str, object]]:
    """Book a seat and decrement availability in one transaction."""
    with transaction_scope() as connection:
        customer = customer_repository.get_by_id(connection, customer_id)
        if customer is None:
            logger.warning("Cannot book flight: customer %s not found", customer_id)
            return None

        flight = flight_repository.lock_for_booking(connection, flight_id)
        if flight is None or flight["available_seats"] < 1:
            logger.warning("Flight %s is missing or has no available seats", flight_id)
            return None

        booking = {
            "booking_id": booking_repository.next_id(connection),
            "customer_id": customer["customer_id"],
            "booking_type": "flight",
            "item_id": flight["flight_id"],
            "amount": float(flight["price"]),
            "status": "pending",
        }
        if not flight_repository.decrement_seats(connection, flight["flight_id"]):
            return None
        booking_repository.insert(connection, booking, flight["price"])

    logger.info("Booking %s completed successfully", booking["booking_id"])
    return booking
