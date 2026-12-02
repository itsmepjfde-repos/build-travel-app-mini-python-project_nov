"""Hotel HTTP endpoints."""

from typing import Dict, List

from fastapi import APIRouter, HTTPException

from travelapp.schemas.bookings import BookingRequest
from travelapp.services import hotels as hotel_service


router = APIRouter(prefix="/hotels", tags=["hotels"])


@router.get("")
def list_hotels() -> List[Dict[str, object]]:
    return hotel_service.get_all_hotels()


@router.get("/search")
def search_hotels(city: str) -> List[Dict[str, object]]:
    return hotel_service.search_hotels(city)


@router.get("/{hotel_id}")
def get_hotel(hotel_id: str) -> Dict[str, object]:
    hotel = hotel_service.get_hotel_by_id(hotel_id)
    if hotel is None:
        raise HTTPException(status_code=404, detail="Hotel not found.")
    return hotel


@router.post("/{hotel_id}/book", status_code=201)
def book_hotel(hotel_id: str, request: BookingRequest) -> Dict[str, object]:
    booking = hotel_service.book_hotel(request.customer_id, hotel_id)
    if booking is None:
        raise HTTPException(
            status_code=400,
            detail=(
                "Hotel booking could not be completed. Check the customer, "
                "hotel, and room availability."
            ),
        )
    return booking
