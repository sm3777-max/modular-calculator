"""Contains functions for validating user input."""
from app.exceptions import InvalidInputError

def validate_calculation_input(parts: list[str]):
    """Validates that input for a calculation is in the correct format."""
    if len(parts) != 3:
        raise InvalidInputError("Invalid format. Use: <operand1> <operator> <operand2>")
    
    operator = parts[1]
    valid_operators = ['+', '-', '*', '/', '**', 'sqrt']
    if operator not in valid_operators:
        raise InvalidInputError(f"Invalid operator '{operator}'. Use one of {valid_operators}.")

    try:
        float(parts[0])
        float(parts[2])
    except ValueError:
        raise InvalidInputError("Invalid operands. Both operands must be numeric.") from None