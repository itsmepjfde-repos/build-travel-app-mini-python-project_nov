"""Customer persistence queries."""

from typing import Any, Dict, List, Optional


def get_by_id(connection: Any, customer_id: str) -> Optional[Dict[str, object]]:
    cursor = connection.cursor(dictionary=True)
    try:
        cursor.execute(
            "SELECT customer_id, name, email FROM customers "
            "WHERE LOWER(customer_id) = LOWER(%s) LIMIT 1",
            (customer_id.strip(),),
        )
        return cursor.fetchone()
    finally:
        cursor.close()


def get_by_email(connection: Any, email: str) -> Optional[Dict[str, object]]:
    cursor = connection.cursor(dictionary=True)
    try:
        cursor.execute(
            "SELECT customer_id, name, email FROM customers "
            "WHERE LOWER(email) = LOWER(%s) LIMIT 1",
            (email,),
        )
        return cursor.fetchone()
    finally:
        cursor.close()


def list_all(connection: Any) -> List[Dict[str, object]]:
    cursor = connection.cursor(dictionary=True)
    try:
        cursor.execute(
            "SELECT customer_id, name, email FROM customers ORDER BY customer_id"
        )
        return cursor.fetchall()
    finally:
        cursor.close()


def next_id(connection: Any) -> str:
    cursor = connection.cursor(dictionary=True)
    try:
        cursor.execute("SELECT customer_id FROM customers FOR UPDATE")
        numbers = [
            int(row["customer_id"][1:])
            for row in cursor.fetchall()
            if row["customer_id"].startswith("C")
            and row["customer_id"][1:].isdigit()
        ]
        return "C{0:03d}".format(max(numbers, default=0) + 1)
    finally:
        cursor.close()


def insert(
    connection: Any, customer_id: str, name: str, email: str
) -> Dict[str, object]:
    cursor = connection.cursor()
    try:
        cursor.execute(
            "INSERT INTO customers (customer_id, name, email) VALUES (%s, %s, %s)",
            (customer_id, name, email),
        )
        return {"customer_id": customer_id, "name": name, "email": email}
    finally:
        cursor.close()
