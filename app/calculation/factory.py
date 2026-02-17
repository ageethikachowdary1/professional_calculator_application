from __future__ import annotations

from app.calculation.calculation import Calculation
from app.operation.add import Add
from app.operation.subtract import Subtract
from app.operation.multiply import Multiply
from app.operation.divide import Divide
from app.operation.base import Operation


class CalculationFactory:
    _registry: dict[str, type[Operation]] = {
        Add.symbol: Add,
        Subtract.symbol: Subtract,
        Multiply.symbol: Multiply,
        Divide.symbol: Divide,
    }

    @classmethod
    def create(cls, op_symbol: str, a: float, b: float) -> Calculation:
        op_symbol = op_symbol.strip()

        if op_symbol not in cls._registry:
            raise ValueError(f"Unsupported operation: {op_symbol}")

        operation = cls._registry[op_symbol]()
        return Calculation(operation=operation, a=a, b=b)
