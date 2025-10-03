import pytest
from app.exceptions import CalculatorError, InvalidInputError

def test_exception_raising():
    with pytest.raises(InvalidInputError):
        raise InvalidInputError("Test message")

def test_exception_base_class():
    with pytest.raises(CalculatorError):
        raise InvalidInputError("Test message")