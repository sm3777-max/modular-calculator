"""Defines arithmetic operations using the Strategy and Factory patterns."""
import math
from abc import ABC, abstractmethod
from app.exceptions import InvalidOperationError

class Operation(ABC):
    """Abstract base class for an operation (Strategy interface)."""
    @abstractmethod
    def execute(self, a: float, b: float) -> float:
        """Executes the operation with two operands."""
        pass  # pragma: no cover

class Add(Operation):
    """Adds two numbers."""
    def execute(self, a: float, b: float) -> float:
        return a + b

class Subtract(Operation):
    """Subtracts two numbers."""
    def execute(self, a: float, b: float) -> float:
        return a - b

class Multiply(Operation):
    """Multiplies two numbers."""
    def execute(self, a: float, b: float) -> float:
        return a * b

class Divide(Operation):
    """Divides two numbers, with error handling for division by zero."""
    def execute(self, a: float, b: float) -> float:
        if b == 0:
            raise ValueError("Cannot divide by zero.")
        return a / b

class Power(Operation):
    """Raises a number to the power of another."""
    def execute(self, a: float, b: float) -> float:
        return a ** b

class Root(Operation):
    """Calculates the nth root of a number."""
    def execute(self, a: float, b: float) -> float:
        if a < 0 and b % 2 == 0:
            raise ValueError("Cannot calculate an even root of a negative number.")
        return a ** (1/b)

class OperationFactory:
    """Factory for creating operation objects based on operator strings."""
    @staticmethod
    def create_operation(operator_str: str) -> Operation:
        """Creates an operation instance from a string."""
        operations = {
            '+': Add,
            '-': Subtract,
            '*': Multiply,
            '/': Divide,
            '**': Power,
            'sqrt': Root
        }
        try:
            return operations[operator_str]()
        except KeyError:
            raise InvalidOperationError(f"Unknown operator: {operator_str}") from None