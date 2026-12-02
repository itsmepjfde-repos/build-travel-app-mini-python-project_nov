"""Booking persistence queries."""

from typing import Any, Dict, List, Optional


def next_id(connection: Any) -> str:
    cursor = connection.cursor(dictionary=True)
    try:
        cursor.execute("SELECT booking_id FROM bookings FOR UPDATE")
        numbers = [
            int(row["booking_id"][1:])
            for row in cursor.fetchall()
            if row["booking_id"].startswith("B")
            and row["booking_id"][1:].isdigit()
        ]
        return "B{0:03d}".format(max(numbers, default=0) + 1)
    finally:
        cursor.close()


def insert(connection: Any, booking: Dict[str, object], amount: Any) -> None:
    cursor = connection.cursor()
    try:
        cursor.execute(
            "INSERT INTO bookings "
            "(booking_id, customer_id, booking_type, item_id, amount, status) "
            "VALUES (%s, %s, %s, %s, %s, %s)",
            (
                booking["booking_id"],
                booking["customer_id"],
                booking["booking_type"],
                booking["item_id"],
                amount,
                booking["status"],
            ),
        )
    finally:
        cursor.close()


def get_by_id(connection: Any, booking_id: str) -> Optional[Dict[str, object]]:
    cursor = connection.cursor(dictionary=True)
    try:
        cursor.execute(
            "SELECT booking_id, customer_id, booking_type, item_id, amount, status "
            "FROM bookings WHERE LOWER(booking_id) = LOWER(%s) LIMIT 1",
            (booking_id.strip(),),
        )
        row = cursor.fetchone()
        return _record(row) if row is not None else None
    finally:
        cursor.close()


def lock_for_payment(
    connection: Any, booking_id: str
) -> Optional[Dict[str, object]]:
    cursor = connection.cursor(dictionary=True)
    try:
        cursor.execute(
            "SELECT booking_id, customer_id, booking_type, item_id, amount, status "
            "FROM bookings WHERE LOWER(booking_id) = LOWER(%s) FOR UPDATE",
            (booking_id.strip(),),
        )
        return cursor.fetchone()
    finally:
        cursor.close()


def mark_paid(connection: Any, booking_id: str) -> None:
    cursor = connection.cursor()
    try:
        cursor.execute(
            "UPDATE bookings SET status = 'paid' WHERE booking_id = %s",
            (booking_id,),
        )
    finally:
        cursor.close()


def list_all(connection: Any) -> List[Dict[str, object]]:
    cursor = connection.cursor(dictionary=True)
    try:
        cursor.execute(
            "SELECT booking_id, customer_id, booking_type, item_id, amount, status "
            "FROM bookings ORDER BY booking_id"
        )
        return [_record(row) for row in cursor.fetchall()]
    finally:
        cursor.close()


def _record(row: Dict[str, object]) -> Dict[str, object]:
    return {**row, "amount": float(row["amount"])}
