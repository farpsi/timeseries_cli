"""Класс-анализатор временного ряда с магическими методами и @classmethod."""
import json
from pathlib import Path

from ..decorators.tools import log_calls, cache_result


class TemperatureSeries:
    """Временной ряд температур."""

    def __init__(self, points: list[dict]):
        self._points = points

    def __len__(self) -> int:
        return len(self._points)

    def __str__(self) -> str:
        return f"TemperatureSeries(points={len(self)}, min={self.min()}, max={self.max()})"

    def __iter__(self):
        return iter(self._points)

    def __call__(self, index: int) -> dict:
        return self._points[index]

    @classmethod
    def from_json(cls, path: str) -> "TemperatureSeries":
        data = json.loads(Path(path).read_text(encoding="utf-8"))
        return cls(data)

    @classmethod
    def from_raw_temperatures(cls, values: list[float]) -> "TemperatureSeries":
        return cls([{"timestamp": f"t{i}", "temperature": v} for i, v in enumerate(values)])

    @log_calls
    @cache_result
    def min(self) -> float:
        return min(p["temperature"] for p in self._points)

    @log_calls
    @cache_result
    def max(self) -> float:
        return max(p["temperature"] for p in self._points)

    @log_calls
    def mean(self) -> float:
        return sum(p["temperature"] for p in self._points) / len(self._points)

    def stats(self) -> dict:
        return {"count": len(self), "min": self.min(), "max": self.max(), "mean": round(self.mean(), 2)}