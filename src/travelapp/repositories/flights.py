"""Flight persistence queries."""

from datetime import datetime
from typing import Any, Dict, List, Optional


def _record(row: Dict[str, object]) -> Dict[str, object]:
    row["price"] = float(row["price"])
    departure = row["departure"]
    if isinstance(departure, datetime):
        row["departure"] = departure.strftime("%Y-%m-%d %H:%M")
    return row


def list_all(connection: Any) -> List[Dict[str, object]]:
    cursor = connection.cursor(dictionary=True)
    try:
        cursor.execute(
            "SELECT flight_id, airline, source, destination, departure, price, "
            "available_seats FROM flights ORDER BY flight_id"
        )
        return [_record(row) for row in cursor.fetchall()]
    finally:
        cursor.close()


def search(
    connection: Any, source: str, destination: str
) -> List[Dict[str, object]]:
    cursor = connection.cursor(dictionary=True)
    try:
        cursor.execute(
            "SELECT flight_id, airline, source, destination, departure, price, "
            "available_seats FROM flights WHERE LOWER(source) = LOWER(%s) "
            "AND LOWER(destination) = LOWER(%s) ORDER BY departure",
            (source.strip(), destination.strip()),
        )
        return [_record(row) for row in cursor.fetchall()]
    finally:
        cursor.close()


def get_by_id(connection: Any, flight_id: str) -> Optional[Dict[str, object]]:
    cursor = connection.cursor(dictionary=True)
    try:
        cursor.execute(
            "SELECT flight_id, airline, source, destination, departure, price, "
            "available_seats FROM flights "
            "WHERE LOWER(flight_id) = LOWER(%s) LIMIT 1",
            (flight_id.strip(),),
        )
        row = cursor.fetchone()
        return _record(row) if row is not None else None
    finally:
        cursor.close()


def lock_for_booking(connection: Any, flight_id: str) -> Optional[Dict[str, object]]:
    cursor = connection.cursor(dictionary=True)
    try:
        cursor.execute(
            "SELECT flight_id, price, available_seats FROM flights "
            "WHERE LOWER(flight_id) = LOWER(%s) FOR UPDATE",
            (flight_id.strip(),),
        )
        row = cursor.fetchone()
        return row
    finally:
        cursor.close()


def decrement_seats(connection: Any, flight_id: str) -> bool:
    cursor = connection.cursor()
    try:
        cursor.execute(
            "UPDATE flights SET available_seats = available_seats - 1 "
            "WHERE flight_id = %s AND available_seats > 0",
            (flight_id,),
        )
        return cursor.rowcount == 1
    finally:
        cursor.close()
