"""Flight HTTP endpoints."""

from typing import Dict, List

from fastapi import APIRouter, HTTPException

from travelapp.schemas.bookings import BookingRequest
from travelapp.services import flights as flight_service


router = APIRouter(prefix="/flights", tags=["flights"])


@router.get("")
def list_flights() -> List[Dict[str, object]]:
    return flight_service.get_all_flights()


@router.get("/search")
def search_flights(source: str, destination: str) -> List[Dict[str, object]]:
    return flight_service.search_flights(source, destination)


@router.get("/{flight_id}")
def get_flight(flight_id: str) -> Dict[str, object]:
    flight = flight_service.get_flight_by_id(flight_id)
    if flight is None:
        raise HTTPException(status_code=404, detail="Flight not found.")
    return flight


@router.post("/{flight_id}/book", status_code=201)
def book_flight(flight_id: str, request: BookingRequest) -> Dict[str, object]:
    booking = flight_service.book_flight(request.customer_id, flight_id)
    if booking is None:
        raise HTTPException(
            status_code=400,
            detail=(
                "Flight booking could not be completed. Check the customer, "
                "flight, and seat availability."
            ),
        )
    return booking
