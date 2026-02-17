import pytest
from app.operation.add import Add
from app.operation.subtract import Subtract
from app.operation.multiply import Multiply
from app.operation.divide import Divide


@pytest.mark.parametrize(
    "op_cls,a,b,expected",
    [
        (Add, 1, 2, 3),
        (Add, -1, 1, 0),
        (Subtract, 5, 2, 3),
        (Multiply, 4, 3, 12),
        (Divide, 10, 2, 5),
    ],
)
def test_operations_apply(op_cls, a, b, expected):
    op = op_cls()
    assert op.apply(a, b) == expected


def test_divide_by_zero_raises():
    op = Divide()
    with pytest.raises(ZeroDivisionError):
        op.apply(5, 0)
