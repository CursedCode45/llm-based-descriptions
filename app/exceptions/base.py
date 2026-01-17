class AppError(Exception):
    """Base class for all application exceptions."""
    def __init__(self, message: str):
        self.message = message

class NotFoundError(AppError):
    """Resource not found error."""

class ValidationError(AppError):
    """Invalid input or business rule violation."""