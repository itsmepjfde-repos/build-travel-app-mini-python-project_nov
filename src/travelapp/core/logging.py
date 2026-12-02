"""Shared configuration for the application's built-in logging."""

import logging


def configure_logging(level: int = logging.DEBUG) -> None:
    """Configure console logging with timestamps and module names."""
    logging.basicConfig(
        level=level,
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
        datefmt="%H:%M:%S",
    )


def get_logger(name: str) -> logging.Logger:
    """Return a named logger for the module that requests it."""
    return logging.getLogger(name)
