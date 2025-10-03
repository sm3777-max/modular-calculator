import pytest
from app.input_validators import validate_calculation_input
from app.exceptions import InvalidInputError

@pytest.mark.parametrize("valid_input", [
    ['1', '+', '2'], ['-5.5', '*', '3'], ['10', 'sqrt', '2']
])
def test_validate_calculation_input_valid(valid_input):
    # Should not raise any exception
    validate_calculation_input(valid_input)

@pytest.mark.parametrize("invalid_input, error_msg", [
    (['1', '+'], "Invalid format."),
    (['1', 'plus', '2'], "Invalid operator 'plus'."),
    (['a', '+', '2'], "Invalid operands."),
    (['1', '+', 'b'], "Invalid operands.")
])
def test_validate_calculation_input_invalid(invalid_input, error_msg):
    with pytest.raises(InvalidInputError, match=error_msg):
        validate_calculation_input(invalid_input)