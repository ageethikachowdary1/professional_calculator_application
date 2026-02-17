from __future__ import annotations
from dataclasses import dataclass
from app.operation.base import Operation


@dataclass(frozen=True)
class Calculation:
    operation: Operation
    a: float
    b: float

    def result(self) -> float:
        return self.operation.apply(self.a, self.b)

    def __str__(self) -> str:
        return f"{self.a} {self.operation.symbol} {self.b} = {self.result()}"
