"""Customer request and response schemas."""

from pydantic import BaseModel


class CustomerRegistration(BaseModel):
    name: str
    email: str
