"""FastAPI application entry point."""

from fastapi import FastAPI

from travelapp.api.v1.router import router as v1_router


app = FastAPI(title="Travel Booking API")
app.include_router(v1_router, prefix="/api/v1")


@app.get("/")
def health_check() -> dict:
    return {"status": "ok"}
