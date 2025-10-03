"""Represents a single calculation with operands and an operation."""
from app.operations import Operation

class Calculation:
    """Encapsulates the elements of a single arithmetic calculation."""
    def __init__(self, a: float, b: float, operation: Operation):
        self.a = a
        self.b = b
        self.operation = operation

    def get_result(self) -> float:
        """Performs the calculation and returns the result."""
        return self.operation.execute(self.a, self.b)