"""Pooled MySQL connections and transaction scopes."""

from contextlib import contextmanager
from threading import Lock
from typing import Any

from mysql.connector.pooling import MySQLConnectionPool

from travelapp.core.config import get_settings


_pool: Any = None
_pool_lock = Lock()


def _get_pool() -> Any:
    global _pool
    if _pool is None:
        with _pool_lock:
            if _pool is None:
                settings = get_settings()
                _pool = MySQLConnectionPool(
                    pool_name="travel_app",
                    pool_size=settings.db_pool_size,
                    host=settings.db_host,
                    port=settings.db_port,
                    user=settings.db_user,
                    password=settings.db_password,
                    database=settings.db_name,
                )
    return _pool


def get_connection() -> Any:
    """Return a pooled MySQL connection."""
    return _get_pool().get_connection()


@contextmanager
def connection_scope() -> Any:
    """Return a connection to the pool and roll back unfinished work on errors."""
    connection = get_connection()
    try:
        yield connection
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()


@contextmanager
def transaction_scope() -> Any:
    """Commit a unit of work on success and roll it back if it fails."""
    with connection_scope() as connection:
        yield connection
        connection.commit()
