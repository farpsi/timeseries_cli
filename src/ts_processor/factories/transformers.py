""" Фабрики замыкания для фильтрации и преобраования временных рядов """
from typing import Callable

def make_threshold_filter(min_temp: float, max_temp: float) -> Callable[[list[dict]], list[dict]]:
    """ Фильтр по диапазону температур"""
    def filter(data: list[dict]) -> list[dict]:
        return [p for p in data if min_temp <= p["temperature"] <= max_temp]
    return filter

def make_time_window_filter(start: str, end: str) -> Callable[[list[dict]], list[dict]]:
    """ Фильтр по временному окну (ISO-строки)"""
    def _filter(data: list[dict]) -> list[dict]:
        return [p for p in data if start <= p["timestamp"] <= end]
    return _filter

def make_moving_average(window: int):
    if window <= 0:
        raise ValueError("window must be positive")

    def _transform(data):
        result = []
        running = 0.0
        for i, point in enumerate(data):
            running += point["temperature"]
            if i >= window:
                running -= data[i - window]["temperature"]
            count = min(i + 1, window)
            result.append({**point, "temperature": round(running / count, 2)})
        return result

    return _transform

def make_unit_converter(to_unit: str = "fahrenheit") -> Callable[[list[dict]], list[dict]]:
    """Конвертер Цельсий -> Фаренгейт или Кельвин."""
    def _convert(data: list[dict]) -> list[dict]:
        out = []
        for p in data:
            t = p["temperature"]
            if to_unit == "fahrenheit":
                t = t * 9 / 5 + 32
            elif to_unit == "kelvin":
                t = t + 273.15
            out.append({**p, "temperature": round(t, 2)})
        return out
    return _convert
