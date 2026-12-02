"""Hotel persistence queries."""

from typing import Any, Dict, List, Optional


def list_all(connection: Any) -> List[Dict[str, object]]:
    cursor = connection.cursor(dictionary=True)
    try:
        cursor.execute(
            "SELECT hotel_id, name, city, nightly_rate, rooms_available "
            "FROM hotels ORDER BY hotel_id"
        )
        return [
            {**row, "nightly_rate": float(row["nightly_rate"])}
            for row in cursor.fetchall()
        ]
    finally:
        cursor.close()


def search(connection: Any, city: str) -> List[Dict[str, object]]:
    cursor = connection.cursor(dictionary=True)
    try:
        cursor.execute(
            "SELECT hotel_id, name, city, nightly_rate, rooms_available "
            "FROM hotels WHERE LOWER(city) = LOWER(%s) ORDER BY hotel_id",
            (city.strip(),),
        )
        return [
            {**row, "nightly_rate": float(row["nightly_rate"])}
            for row in cursor.fetchall()
        ]
    finally:
        cursor.close()


def get_by_id(connection: Any, hotel_id: str) -> Optional[Dict[str, object]]:
    cursor = connection.cursor(dictionary=True)
    try:
        cursor.execute(
            "SELECT hotel_id, name, city, nightly_rate, rooms_available "
            "FROM hotels WHERE LOWER(hotel_id) = LOWER(%s) LIMIT 1",
            (hotel_id.strip(),),
        )
        row = cursor.fetchone()
        if row is None:
            return None
        return {**row, "nightly_rate": float(row["nightly_rate"])}
    finally:
        cursor.close()


def lock_for_booking(connection: Any, hotel_id: str) -> Optional[Dict[str, object]]:
    cursor = connection.cursor(dictionary=True)
    try:
        cursor.execute(
            "SELECT hotel_id, nightly_rate, rooms_available FROM hotels "
            "WHERE LOWER(hotel_id) = LOWER(%s) FOR UPDATE",
            (hotel_id.strip(),),
        )
        return cursor.fetchone()
    finally:
        cursor.close()


def decrement_rooms(connection: Any, hotel_id: str) -> bool:
    cursor = connection.cursor()
    try:
        cursor.execute(
            "UPDATE hotels SET rooms_available = rooms_available - 1 "
            "WHERE hotel_id = %s AND rooms_available > 0",
            (hotel_id,),
        )
        return cursor.rowcount == 1
    finally:
        cursor.close()
