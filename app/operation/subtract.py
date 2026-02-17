from __future__ import annotations
from app.operation.base import Operation


class Subtract(Operation):
    symbol = "-"

    def apply(self, a: float, b: float) -> float:
        return a - b
