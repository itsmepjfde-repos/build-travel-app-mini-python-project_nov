"""Application settings loaded from environment variables and a local .env."""

import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv

from travelapp.core.exceptions import DatabaseConfigurationError


PROJECT_ROOT = Path(__file__).resolve().parents[3]


@dataclass(frozen=True)
class Settings:
    db_host: str
    db_port: int
    db_user: str
    db_password: str
    db_name: str
    db_pool_size: int


def get_settings() -> Settings:
    """Read settings on demand so process environment overrides .env values."""
    load_dotenv(PROJECT_ROOT / ".env")
    db_user = os.getenv("TRAVEL_DB_USER")
    if not db_user:
        raise DatabaseConfigurationError(
            "Set TRAVEL_DB_USER in the environment or project .env file."
        )

    return Settings(
        db_host=os.getenv("TRAVEL_DB_HOST", "127.0.0.1"),
        db_port=int(os.getenv("TRAVEL_DB_PORT", "3306")),
        db_user=db_user,
        db_password=os.getenv("TRAVEL_DB_PASSWORD", ""),
        db_name=os.getenv("TRAVEL_DB_NAME", "Travelapp_NovMorning"),
        db_pool_size=int(os.getenv("TRAVEL_DB_POOL_SIZE", "5")),
    )
