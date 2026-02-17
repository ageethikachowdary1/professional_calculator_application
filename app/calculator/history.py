from __future__ import annotations
from dataclasses import dataclass, field
from typing import List
from app.calculation.calculation import Calculation


@dataclass
class History:
    items: List[Calculation] = field(default_factory=list)

    def add(self, calc: Calculation) -> None:
        self.items.append(calc)

    def lines(self) -> list[str]:
        return [str(c) for c in self.items]

    def clear(self) -> None:
        self.items.clear()
