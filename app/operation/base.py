from __future__ import annotations
from abc import ABC, abstractmethod


class Operation(ABC):
    symbol: str

    @abstractmethod
    def apply(self, a: float, b: float) -> float:
        raise NotImplementedError  # pragma: no cover


