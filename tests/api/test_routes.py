"""Smoke tests for the registered API route paths."""

import unittest

from travelapp.main import app


class ApiRouteTests(unittest.TestCase):
    def test_api_routes_are_versioned(self) -> None:
        paths = set(app.openapi()["paths"])
        self.assertIn("/api/v1/customers", paths)
        self.assertIn("/api/v1/flights/search", paths)
        self.assertIn("/api/v1/hotels/{hotel_id}/book", paths)
        self.assertIn("/api/v1/payments/{booking_id}", paths)


if __name__ == "__main__":
    unittest.main()
