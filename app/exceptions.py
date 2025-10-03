"""Custom exceptions for the calculator application."""

class CalculatorError(Exception):
    """Base exception class for the calculator."""
    pass  # pragma: no cover

class InvalidOperationError(CalculatorError):
    """Raised when an invalid operation is encountered."""
    pass  # pragma: no cover

class InvalidInputError(CalculatorError):
    """Raised when user input is invalid."""
    pass  # pragma: no cover

class ConfigurationError(CalculatorError):
    """Raised for configuration-related errors."""
    pass  # pragma: no cover