import pytest
from app.calculation.calculation import Calculation
from app.calculation.factory import CalculationFactory
from app.calculator.history import History
from app.operation.add import Add


def test_calculation_result_and_str():
    calc = Calculation(operation=Add(), a=4, b=5)
    assert calc.result() == 9
    assert str(calc) == "4 + 5 = 9"


@pytest.mark.parametrize(
    "symbol,a,b,expected",
    [
        ("+", 2, 3, 5),
        ("-", 10, 4, 6),
        ("*", 3, 7, 21),
        ("/", 8, 2, 4),
    ],
)
def test_factory_create_and_compute(symbol, a, b, expected):
    calc = CalculationFactory.create(symbol, a, b)
    assert calc.result() == expected


def test_factory_invalid_operation():
    with pytest.raises(ValueError):
        CalculationFactory.create("%", 1, 2)


def test_history_add_list_clear():
    h = History()
    assert h.lines() == []

    c = CalculationFactory.create("+", 1, 2)
    h.add(c)
    assert h.lines() == ["1 + 2 = 3"]

    h.clear()
    assert h.lines() == []
