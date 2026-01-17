from app.exceptions.base import AppError, NotFoundError, ValidationError


class GeneratedItemNotFoundError(NotFoundError):
    """Raised when a generated item is not found"""

class NegativeNumVariantsError(ValidationError):
    """Raised when a negative number of variants is encountered"""

class EmptyTopicError(ValidationError):
    """Raised when an empty topic is encountered"""