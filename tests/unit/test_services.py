"""Unit tests for service-layer rules and transaction orchestration."""

import unittest
from contextlib import contextmanager
from decimal import Decimal
from unittest.mock import patch

from travelapp.services import flights, payments


class FakeConnection:
    def __init__(self) -> None:
        self.commits = 0
        self.rollbacks = 0


@contextmanager
def fake_transaction(connection: FakeConnection):
    try:
        yield connection
    except Exception:
        connection.rollbacks += 1
        raise
    else:
        connection.commits += 1


class FlightBookingTests(unittest.TestCase):
    def test_booking_reserves_seat_and_persists_in_one_transaction(self) -> None:
        connection = FakeConnection()
        price = Decimal("4500.00")
        with (
            patch(
                "travelapp.services.flights.transaction_scope",
                return_value=fake_transaction(connection),
            ),
            patch(
                "travelapp.services.flights.customer_repository.get_by_id",
                return_value={
                    "customer_id": "C001",
                    "name": "Test",
                    "email": "t@example.com",
                },
            ),
            patch(
                "travelapp.services.flights.flight_repository.lock_for_booking",
                return_value={
                    "flight_id": "FL101",
                    "price": price,
                    "available_seats": 3,
                },
            ),
            patch(
                "travelapp.services.flights.flight_repository.decrement_seats",
                return_value=True,
            ),
            patch(
                "travelapp.services.flights.booking_repository.next_id",
                return_value="B014",
            ),
            patch("travelapp.services.flights.booking_repository.insert") as insert,
        ):
                booking = flights.book_flight("C001", "FL101")

        self.assertEqual(booking["booking_id"], "B014")
        self.assertEqual(booking["amount"], 4500.0)
        self.assertEqual(connection.commits, 1)
        insert.assert_called_once_with(
            connection,
            booking,
            price,
        )


class PaymentTests(unittest.TestCase):
    def test_total_amount_must_be_positive(self) -> None:
        self.assertEqual(
            payments.calculate_total_amount(
                {"booking_id": "B001", "amount": Decimal("4500.00")}
            ),
            4500.0,
        )
        with self.assertRaises(ValueError):
            payments.calculate_total_amount(
                {"booking_id": "B001", "amount": Decimal("0.00")}
            )


if __name__ == "__main__":
    unittest.main()
