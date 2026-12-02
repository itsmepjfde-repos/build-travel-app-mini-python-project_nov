"""Payment HTTP endpoints."""

from typing import Dict

from fastapi import APIRouter, HTTPException

from travelapp.services import payments as payment_service


router = APIRouter(prefix="/payments", tags=["payments"])


@router.get("/{booking_id}/total")
def payment_total(booking_id: str) -> Dict[str, object]:
    booking = payment_service.get_booking(booking_id)
    if booking is None:
        raise HTTPException(status_code=404, detail="Booking not found.")
    return {
        "booking_id": booking["booking_id"],
        "amount": payment_service.calculate_total_amount(booking),
    }


@router.post("/{booking_id}")
def payment_process(booking_id: str) -> Dict[str, object]:
    booking = payment_service.get_booking(booking_id)
    if booking is None:
        raise HTTPException(status_code=404, detail="Booking not found.")
    if booking["status"] == "paid":
        raise HTTPException(status_code=409, detail="Booking has already been paid.")

    payment = payment_service.process_payment(booking_id)
    if payment is None:
        raise HTTPException(status_code=400, detail="Payment could not be processed.")
    return {**payment, "receipt": payment_service.generate_receipt(payment)}
