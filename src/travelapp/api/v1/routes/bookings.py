"""Booking HTTP endpoints."""

from typing import Dict, List

from fastapi import APIRouter

from travelapp.services.bookings import list_bookings


router = APIRouter(prefix="/bookings", tags=["bookings"])


@router.get("")
def get_bookings() -> List[Dict[str, object]]:
    return list_bookings()
