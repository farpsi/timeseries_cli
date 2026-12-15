import pytest
from src.ts_processor.analyzers.analyzer import TemperatureSeries


def test_series_len(winter_series):
    assert len(TemperatureSeries(winter_series)) == 5


def test_series_min_max(winter_series):
    s = TemperatureSeries(winter_series)
    assert s.min() == -20.0
    assert s.max() == 14.22


def test_series_mean(winter_series):
    s = TemperatureSeries(winter_series)
    expected = (-15.0 - 6.7 - 3.7 + 14.22 - 20.0) / 5   # -6.236
    assert s.mean() == pytest.approx(expected, rel=1e-6)


def test_series_stats(winter_series):
    s = TemperatureSeries(winter_series)
    st = s.stats()
    assert st["count"] == 5
    assert st["min"] == -20.0
    assert st["max"] == 14.22
    assert st["mean"] == pytest.approx(-6.236, rel=1e-3)


def test_series_iter_and_call(winter_series):
    s = TemperatureSeries(winter_series)
    assert [p["temperature"] for p in s] == [-15.0, -6.7, -3.7, 14.22, -20.0]
    assert s(3)["temperature"] == 14.22


def test_series_from_raw_temperatures():
    s = TemperatureSeries.from_raw_temperatures([-15.0, -6.7, -3.7, 14.22, -20.0])
    assert len(s) == 5
    assert s(0)["timestamp"] == "t0"
    assert s.max() == 14.22


def test_series_str(winter_series):
    s = TemperatureSeries(winter_series)
    text = str(s)
    assert "points=5" in text
    assert "min=-20.0" in text
    assert "max=14.22" in text