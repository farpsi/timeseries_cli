"""Граничные случаи: пустой ввод, несуществующий файл, деление на ноль и т.п."""
import json
import pytest

from src.ts_processor.analyzers.analyzer import TemperatureSeries


def test_from_json_missing_file_raises(tmp_path):
    with pytest.raises(FileNotFoundError):
        TemperatureSeries.from_json(str(tmp_path / "nope.json"))


def test_from_json_broken_json_raises(tmp_path):
    p = tmp_path / "bad.json"
    p.write_text("{not json", encoding="utf-8")
    with pytest.raises(json.JSONDecodeError):
        TemperatureSeries.from_json(str(p))


def test_empty_series_len_zero():
    assert len(TemperatureSeries([])) == 0


def test_empty_series_mean_raises_zero_division():
    with pytest.raises(ZeroDivisionError):
        TemperatureSeries([]).mean()


def test_empty_series_min_raises():
    with pytest.raises(ValueError):
        TemperatureSeries([]).min()


def test_from_raw_temperatures_roundtrip():
    s = TemperatureSeries.from_raw_temperatures([1.0, 2.0])
    assert [p["temperature"] for p in s] == [1.0, 2.0]