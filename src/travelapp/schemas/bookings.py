"""Booking request schemas."""

from pydantic import BaseModel


class BookingRequest(BaseModel):
    customer_id: str
