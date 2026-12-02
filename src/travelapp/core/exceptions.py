"""Application-level errors shared by services and API routes."""


class DatabaseConfigurationError(RuntimeError):
    """Raised when required database configuration is missing."""


class DuplicateCustomerError(ValueError):
    """Raised when a customer's email address is already registered."""
