"""Version 1 API router."""

from fastapi import APIRouter

from travelapp.api.v1.routes import bookings, customers, flights, hotels, payments


router = APIRouter()
router.include_router(customers.router)
router.include_router(flights.router)
router.include_router(hotels.router)
router.include_router(bookings.router)
router.include_router(payments.router)
