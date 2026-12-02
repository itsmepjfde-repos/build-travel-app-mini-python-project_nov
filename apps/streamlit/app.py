"""Streamlit interface for the travel booking API."""

import os
from pathlib import Path
from typing import Any, Optional

import requests
import streamlit as st
from dotenv import dotenv_values


API_BASE_URL = (
    os.getenv("TRAVEL_API_URL", "http://127.0.0.1:8000").rstrip("/") + "/api/v1"
)
PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATABASE_NAME = (
    os.getenv("TRAVEL_DB_NAME")
    or dotenv_values(PROJECT_ROOT / ".env").get("TRAVEL_DB_NAME")
    or "Travelapp_NovMorning"
)


def _database_operation(method: str, path: str) -> str:
    """Describe the tables used by the API endpoint for a short UI log."""
    method = method.upper()
    if path == "/customers" or path.startswith("/customers/"):
        operation = "SELECT/INSERT" if method == "POST" else "SELECT"
        return "customers [{0}]".format(operation)
    if path.startswith("/flights/") and path.endswith("/book"):
        return "customers [SELECT], flights [SELECT/UPDATE], bookings [SELECT/INSERT]"
    if path == "/flights" or path.startswith("/flights/"):
        return "flights [SELECT]"
    if path.startswith("/hotels/") and path.endswith("/book"):
        return "customers [SELECT], hotels [SELECT/UPDATE], bookings [SELECT/INSERT]"
    if path == "/hotels" or path.startswith("/hotels/"):
        return "hotels [SELECT]"
    if path == "/bookings":
        return "bookings [SELECT]"
    if path.startswith("/payments/"):
        return "bookings [SELECT/UPDATE]" if method == "POST" else "bookings [SELECT]"
    return "database operation not mapped"


def api_request(
    method: str, path: str, **kwargs: Any
) -> Optional[Any]:
    log_entry = (
        "UI API {0} {1}{2} -> DB {3}.{4}".format(
            method.upper(),
            API_BASE_URL,
            path,
            DATABASE_NAME,
            _database_operation(method, path),
        )
    )
    print(log_entry)
    logs = st.session_state.setdefault("api_console_logs", [])
    logs.append(log_entry)
    del logs[:-20]
    try:
        response = requests.request(
            method, API_BASE_URL + path, timeout=10, **kwargs
        )
        response.raise_for_status()
        return response.json()
    except requests.RequestException as error:
        st.error("API request failed: {0}".format(error))
        return None


def load_customers() -> Optional[list]:
    result = api_request("GET", "/customers")
    return result if isinstance(result, list) else None


def select_customer(customers: list) -> Optional[str]:
    if not customers:
        st.info("Register a customer before making a booking.")
        return None
    options = {
        "{0} - {1}".format(customer["customer_id"], customer["name"]): customer[
            "customer_id"
        ]
        for customer in customers
    }
    label = st.selectbox("Customer", list(options))
    return options[label]


def show_customers() -> None:
    st.header("Customers")
    with st.form("register_customer"):
        name = st.text_input("Name")
        email = st.text_input("Email")
        submitted = st.form_submit_button("Register customer")
    if submitted:
        customer = api_request(
            "POST", "/customers", json={"name": name, "email": email}
        )
        if customer is not None:
            st.success("Registered {0}.".format(customer["customer_id"]))

    customers = load_customers()
    if customers is not None:
        st.dataframe(customers, use_container_width=True)


def show_flights() -> None:
    st.header("Flights")
    with st.form("search_flights"):
        source = st.text_input("Departure city")
        destination = st.text_input("Destination city")
        search = st.form_submit_button("Search flights")

    if search:
        results = api_request(
            "GET",
            "/flights/search",
            params={"source": source, "destination": destination},
        )
        if results is not None:
            st.dataframe(results, use_container_width=True)

    customers = load_customers()
    flights = api_request("GET", "/flights")
    if flights is not None:
        st.subheader("All flights")
        st.dataframe(flights, use_container_width=True)
        if not flights:
            st.info("There are no flights to book.")
        elif customers:
            with st.form("book_flight"):
                customer_id = select_customer(customers)
                flight_id = st.selectbox(
                    "Flight ID", [flight["flight_id"] for flight in flights]
                )
                submitted = st.form_submit_button("Book flight")
            if submitted and customer_id is not None:
                booking = api_request(
                    "POST",
                    "/flights/{0}/book".format(flight_id),
                    json={"customer_id": customer_id},
                )
                if booking is not None:
                    st.success("Flight booked: {0}".format(booking["booking_id"]))


def show_hotels() -> None:
    st.header("Hotels")
    with st.form("search_hotels"):
        city = st.text_input("City")
        search = st.form_submit_button("Search hotels")

    if search:
        results = api_request("GET", "/hotels/search", params={"city": city})
        if results is not None:
            st.dataframe(results, use_container_width=True)

    customers = load_customers()
    hotels = api_request("GET", "/hotels")
    if hotels is not None:
        st.subheader("All hotels")
        st.dataframe(hotels, use_container_width=True)
        if not hotels:
            st.info("There are no hotels to book.")
        elif customers:
            with st.form("book_hotel"):
                customer_id = select_customer(customers)
                hotel_id = st.selectbox(
                    "Hotel ID", [hotel["hotel_id"] for hotel in hotels]
                )
                submitted = st.form_submit_button("Book hotel")
            if submitted and customer_id is not None:
                booking = api_request(
                    "POST",
                    "/hotels/{0}/book".format(hotel_id),
                    json={"customer_id": customer_id},
                )
                if booking is not None:
                    st.success("Hotel booked: {0}".format(booking["booking_id"]))


def show_bookings_and_payments() -> None:
    st.header("Bookings and payments")
    booking_id = st.text_input("Booking ID to pay")
    if st.button("Process payment"):
        if not booking_id.strip():
            st.error("Enter a booking ID.")
        else:
            payment = api_request(
                "POST", "/payments/{0}".format(booking_id.strip())
            )
            if payment is not None:
                st.success("Payment completed.")
                st.code(payment["receipt"])

    bookings = api_request("GET", "/bookings")
    if bookings is not None:
        st.dataframe(bookings, use_container_width=True)


def main() -> None:
    st.set_page_config(page_title="Travel Booking")
    st.title("Travel Booking")
    page = st.sidebar.radio(
        "Choose a section",
        ("Customers", "Flights", "Hotels", "Bookings and payments"),
    )
    if page == "Customers":
        show_customers()
    elif page == "Flights":
        show_flights()
    elif page == "Hotels":
        show_hotels()
    else:
        show_bookings_and_payments()

    with st.sidebar.expander("Console log", expanded=True):
        if st.button("Clear log", key="clear_api_console"):
            st.session_state["api_console_logs"] = []
        logs = st.session_state.get("api_console_logs", [])
        if logs:
            st.code("\n".join(logs), language=None)
        else:
            st.caption("API calls will appear here.")


if __name__ == "__main__":
    main()
