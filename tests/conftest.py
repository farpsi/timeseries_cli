"""Общие фикстуры для всех тестов."""
import pytest


@pytest.fixture
def winter_series():
    """Эталонный ряд температур за 3 декабря 2026 года."""
    return [
        {"timestamp": "2026-12-03T00:00:00", "temperature": -15.0},
        {"timestamp": "2026-12-03T01:00:00", "temperature": -6.7},
        {"timestamp": "2026-12-03T02:00:00", "temperature": -3.7},
        {"timestamp": "2026-12-03T03:00:00", "temperature": 14.22},
        {"timestamp": "2026-12-03T04:00:00", "temperature": -20.0},
    ]