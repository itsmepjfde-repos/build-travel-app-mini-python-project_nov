"""Console entry point for the travel booking application."""

import logging

import mysql.connector

from travelapp.core.exceptions import DatabaseConfigurationError, DuplicateCustomerError
from travelapp.core.logging import configure_logging
from travelapp.services import customers, flights, hotels, payments
from travelapp.services.bookings import list_bookings


logger = logging.getLogger(__name__)


def _show_flights() -> None:
    source = input("Departure city: ").strip()
    destination = input("Destination city: ").strip()
    matching_flights = flights.search_flights(source, destination)
    if not matching_flights:
        print("No flights found for that route.")
        return
    for flight in matching_flights:
        print(
            "{flight_id}: {source} to {destination} | {airline} | "
            "${price:.2f} | {available_seats} seats".format(**flight)
        )


def _book_flight() -> None:
    booking = flights.book_flight(
        input("Customer ID: ").strip(), input("Flight ID: ").strip()
    )
    if booking is not None:
        print("Flight booked. Your booking ID is {0}.".format(booking["booking_id"]))


def _show_hotels() -> None:
    city = input("City: ").strip()
    matching_hotels = hotels.search_hotels(city)
    if not matching_hotels:
        print("No hotels found in that city.")
        return
    for hotel in matching_hotels:
        print(
            "{hotel_id}: {name} | {city} | ${nightly_rate:.2f} per night | "
            "{rooms_available} rooms".format(**hotel)
        )


def _book_hotel() -> None:
    booking = hotels.book_hotel(
        input("Customer ID: ").strip(), input("Hotel ID: ").strip()
    )
    if booking is not None:
        print("Hotel booked. Your booking ID is {0}.".format(booking["booking_id"]))


def _make_payment() -> None:
    payment = payments.process_payment(input("Booking ID to pay: ").strip())
    if payment is not None:
        print(payments.generate_receipt(payment))


def _show_bookings() -> None:
    bookings = list_bookings()
    if not bookings:
        print("There are no bookings yet.")
        return
    for booking in bookings:
        print(
            "{booking_id}: {booking_type} {item_id} for {customer_id} | "
            "${amount:.2f} | {status}".format(**booking)
        )


def main() -> None:
    configure_logging()
    logger.info("Travel booking application started")
    actions = {
        "1": _show_flights,
        "2": _book_flight,
        "3": _show_hotels,
        "4": _book_hotel,
        "5": customers.register_customer,
        "6": _make_payment,
        "7": _show_bookings,
    }

    while True:
        print("\n=== Travel Booking ===")
        print("1. Search Flights")
        print("2. Book Flight")
        print("3. Search Hotels")
        print("4. Book Hotel")
        print("5. Register Customer")
        print("6. Make Payment")
        print("7. View Bookings")
        print("8. Exit")
        choice = input("Choose an option (1-8): ").strip()
        if choice == "8":
            logger.info("Travel booking application closed")
            print("Goodbye!")
            return

        action = actions.get(choice)
        if action is None:
            logger.warning("Invalid menu choice: %s", choice)
            print("Please enter a number from 1 to 8.")
            continue

        try:
            action()
        except DuplicateCustomerError as error:
            logger.warning("Customer registration failed: %s", error)
            print("The request could not be completed: {0}".format(error))
        except (
            OSError,
            ValueError,
            DatabaseConfigurationError,
            mysql.connector.Error,
        ) as error:
            logger.error("Could not complete menu option %s: %s", choice, error)
            print("The request could not be completed: {0}".format(error))


if __name__ == "__main__":
    main()
