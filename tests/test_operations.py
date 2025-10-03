import pytest
from app.operations import OperationFactory, Add, Subtract, Multiply, Divide, Power, Root
from app.exceptions import InvalidOperationError

@pytest.mark.parametrize("a, b, expected", [(1, 2, 3), (-1, 1, 0), (0, 0, 0)])
def test_add(a, b, expected):
    assert Add().execute(a, b) == expected

@pytest.mark.parametrize("a, b, expected", [(5, 3, 2), (-1, -1, 0), (0, 5, -5)])
def test_subtract(a, b, expected):
    assert Subtract().execute(a, b) == expected

@pytest.mark.parametrize("a, b, expected", [(2, 3, 6), (-1, 5, -5), (0, 5, 0)])
def test_multiply(a, b, expected):
    assert Multiply().execute(a, b) == expected

@pytest.mark.parametrize("a, b, expected", [(6, 3, 2), (-10, 2, -5), (5, 2, 2.5)])
def test_divide(a, b, expected):
    assert Divide().execute(a, b) == expected

def test_divide_by_zero():
    with pytest.raises(ValueError, match="Cannot divide by zero."):
        Divide().execute(1, 0)

@pytest.mark.parametrize("a, b, expected", [(2, 3, 8), (5, 0, 1), (4, 0.5, 2)])
def test_power(a, b, expected):
    assert Power().execute(a, b) == expected

@pytest.mark.parametrize("a, b, expected", [(27, 3, 3), (16, 2, 4), (1000, 3, 10)])
def test_root(a, b, expected):
    assert pytest.approx(Root().execute(a, b)) == expected

def test_root_negative_even():
    with pytest.raises(ValueError, match="Cannot calculate an even root of a negative number."):
        Root().execute(-16, 2)

@pytest.mark.parametrize("op_str, op_class", [
    ('+', Add), ('-', Subtract), ('*', Multiply), ('/', Divide), ('**', Power), ('sqrt', Root)
])
def test_operation_factory_valid(op_str, op_class):
    assert isinstance(OperationFactory.create_operation(op_str), op_class)

def test_operation_factory_invalid():
    with pytest.raises(InvalidOperationError, match="Unknown operator: unknown"):
        OperationFactory.create_operation("unknown")