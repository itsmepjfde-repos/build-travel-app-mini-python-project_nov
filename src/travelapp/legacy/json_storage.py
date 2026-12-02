"""Small JSON helpers shared by the travel application modules."""

import json
import logging
import re
from pathlib import Path
from typing import Dict, List


logger = logging.getLogger(__name__)
DATA_DIR = Path(__file__).resolve().parents[3] / "data" / "fixtures"


def load_json(file_name: str) -> List[Dict[str, object]]:
    """Read a JSON list from the data folder and report malformed files."""
    file_path = DATA_DIR / file_name
    logger.debug("Loading JSON data from %s", file_path.name)
    try:
        with file_path.open("r", encoding="utf-8") as data_file:
            records = json.load(data_file)
    except (OSError, json.JSONDecodeError) as error:
        logger.error("Could not load %s: %s", file_path.name, error)
        raise

    if not isinstance(records, list):
        logger.error("%s must contain a JSON list", file_path.name)
        raise ValueError("{0} must contain a JSON list.".format(file_path.name))
    return records


def save_json(file_name: str, records: List[Dict[str, object]]) -> None:
    """Write records to a JSON file using readable indentation."""
    file_path = DATA_DIR / file_name
    logger.debug("Saving JSON data to %s", file_path.name)
    try:
        with file_path.open("w", encoding="utf-8") as data_file:
            json.dump(records, data_file, indent=2)
            data_file.write("\n")
    except OSError as error:
        logger.error("Could not save %s: %s", file_path.name, error)
        raise


def create_booking_record(
    bookings: List[Dict[str, object]],
    customer_id: str,
    booking_type: str,
    item_id: str,
    amount: float,
) -> Dict[str, object]:
    """Append a pending booking with the next sequential B-prefixed ID."""
    next_number = max(
        (
            int(booking["booking_id"][1:])
            for booking in bookings
            if re.match(r"^B\d+$", booking["booking_id"])
        ),
        default=0,
    ) + 1
    booking = {
        "booking_id": "B{0:03d}".format(next_number),
        "customer_id": customer_id,
        "booking_type": booking_type,
        "item_id": item_id,
        "amount": amount,
        "status": "pending",
    }
    bookings.append(booking)
    logger.debug("Created pending booking %s", booking["booking_id"])
    return booking
