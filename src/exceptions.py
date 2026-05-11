class DatasetLoadError(Exception):
    """Raised when a dataset cannot be loaded."""


class DatasetValidationError(Exception):
    """Raised when a dataset does not match the expected structure."""


class DatabaseError(Exception):
    """Raised when a database operation fails."""