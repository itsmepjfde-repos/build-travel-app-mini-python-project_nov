"""Hotel search and booking operations."""

import logging
from typing import Dict, List, Optional

from travelapp.db.connection import connection_scope, transaction_scope
from travelapp.repositories import bookings as booking_repository
from travelapp.repositories import customers as customer_repository
from travelapp.repositories import hotels as hotel_repository


logger = logging.getLogger(__name__)


def get_all_hotels() -> List[Dict[str, object]]:
    """Return all hotels."""
    with connection_scope() as connection:
        return hotel_repository.list_all(connection)


def search_hotels(city: str) -> List[Dict[str, object]]:
    """Find hotels in a city, ignoring letter case."""
    logger.info("Searching hotels in %s", city)
    with connection_scope() as connection:
        matches = hotel_repository.search(connection, city)
    logger.debug("Found %s matching hotels", len(matches))
    return matches


def get_hotel_by_id(hotel_id: str) -> Optional[Dict[str, object]]:
    """Find a hotel by its ID."""
    with connection_scope() as connection:
        hotel = hotel_repository.get_by_id(connection, hotel_id)
    if hotel is None:
        logger.warning("Hotel %s not found", hotel_id)
    else:
        logger.info("Hotel %s found", hotel["hotel_id"])
    return hotel


def book_hotel(customer_id: str, hotel_id: str) -> Optional[Dict[str, object]]:
    """Book one night and decrement room availability in one transaction."""
    with transaction_scope() as connection:
        customer = customer_repository.get_by_id(connection, customer_id)
        if customer is None:
            logger.warning("Cannot book hotel: customer %s not found", customer_id)
            return None

        hotel = hotel_repository.lock_for_booking(connection, hotel_id)
        if hotel is None or hotel["rooms_available"] < 1:
            logger.warning("Hotel %s is missing or has no rooms available", hotel_id)
            return None

        booking = {
            "booking_id": booking_repository.next_id(connection),
            "customer_id": customer["customer_id"],
            "booking_type": "hotel",
            "item_id": hotel["hotel_id"],
            "amount": float(hotel["nightly_rate"]),
            "status": "pending",
        }
        if not hotel_repository.decrement_rooms(connection, hotel["hotel_id"]):
            return None
        booking_repository.insert(connection, booking, hotel["nightly_rate"])

    logger.info("Booking %s completed successfully", booking["booking_id"])
    return booking
