import pytest
from app.calculation import Calculation
from app.operations import Add, Subtract

def test_calculation_get_result():
    calc = Calculation(10, 5, Add())
    assert calc.get_result() == 15

def test_calculation_with_different_strategy():
    calc = Calculation(10, 5, Subtract())
    assert calc.get_result() == 5