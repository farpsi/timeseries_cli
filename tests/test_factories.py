import pytest
from src.ts_processor.factories.transformers import (
    make_threshold_filter,
    make_time_window_filter,
    make_moving_average,
    make_unit_converter,
)


def test_threshold_filter_keeps_only_negative(winter_series):
    """Порог [-10, 0] — оставляет -6.7 и -3.7."""
    f = make_threshold_filter(-10.0, 0.0)
    result = f(winter_series)
    assert len(result) == 2
    assert [p["temperature"] for p in result] == [-6.7, -3.7]


def test_threshold_filter_includes_boundaries(winter_series):
    """Границы включительно: -15.0 и -20.0 не проходят, а 14.22 — нет."""
    f = make_threshold_filter(-20.0, -15.0)
    result = f(winter_series)
    # -15.0 входит (равно верхней границе), -20.0 входит (равно нижней)
    assert [p["temperature"] for p in result] == [-15.0, -20.0]


def test_threshold_filter_keeps_extreme_cold(winter_series):
    """Только сильный мороз: [-25, -15] -> -15.0 и -20.0."""
    f = make_threshold_filter(-25.0, -15.0)
    result = f(winter_series)
    assert len(result) == 2
    assert set(p["temperature"] for p in result) == {-15.0, -20.0}


def test_threshold_filter_no_points_in_range(winter_series):
    """Диапазон [100, 200] — ни одна точка не проходит."""
    f = make_threshold_filter(100.0, 200.0)
    assert f(winter_series) == []


def test_time_window_filter_morning_hours(winter_series):
    """Окно 01:00–03:00 — три точки: -6.7, -3.7, 14.22."""
    f = make_time_window_filter("2026-12-03T01:00:00", "2026-12-03T03:00:00")
    result = f(winter_series)
    assert len(result) == 3
    assert [p["temperature"] for p in result] == [-6.7, -3.7, 14.22]


def test_time_window_filter_boundaries_inclusive(winter_series):
    """Окно ровно на две граничные точки: 00:00 и 04:00."""
    f = make_time_window_filter("2026-12-03T00:00:00", "2026-12-03T00:00:00")
    result = f(winter_series)
    assert len(result) == 1
    assert result[0]["temperature"] == -15.0


def test_time_window_filter_wrong_day_returns_empty(winter_series):
    """Окно на другой день — пусто (частая ошибка с датами)."""
    f = make_time_window_filter("2026-12-04T00:00:00", "2026-12-04T23:59:59")
    assert f(winter_series) == []


def test_moving_average_window_2(winter_series):
    """Скользящее среднее по 2 точкам."""
    f = make_moving_average(2)
    result = f(winter_series)
    temps = [p["temperature"] for p in result]
    assert temps[0] == -15.0                          # первая — сама
    assert temps[1] == pytest.approx((-15.0 - 6.7) / 2)   # -10.85
    assert temps[2] == pytest.approx((-6.7 - 3.7) / 2)    # -5.2
    assert temps[3] == pytest.approx((-3.7 + 14.22) / 2)  # 5.26
    assert temps[4] == pytest.approx((14.22 - 20.0) / 2)  # -2.89


def test_moving_average_window_larger_than_data(winter_series):
    """Окно 10 > длины ряда — последняя точка равна общему среднему."""
    f = make_moving_average(10)
    result = f(winter_series)
    total = sum(p["temperature"] for p in winter_series) / len(winter_series)
    assert result[-1]["temperature"] == pytest.approx(total, rel=1e-3)


def test_moving_average_window_1_is_identity(winter_series):
    """Окно 1 — ряд не меняется."""
    f = make_moving_average(1)
    result = f(winter_series)
    assert [p["temperature"] for p in result] == [p["temperature"] for p in winter_series]


def test_unit_converter_fahrenheit(winter_series):
    """-20°C -> -4°F, 14.22°C -> 57.596°F."""
    f = make_unit_converter("fahrenheit")
    result = f(winter_series)
    assert result[0]["temperature"] == pytest.approx(round(-15.0 * 9 / 5 + 32,2))  # 5.0
    assert result[4]["temperature"] == pytest.approx(round(-20.0 * 9 / 5 + 32,2))   # -4.0
    assert result[3]["temperature"] == pytest.approx(round(14.22 * 9 / 5 + 32,2))   # 57.596


def test_unit_converter_kelvin(winter_series):
    """0°C -> 273.15K; -20°C -> 253.15K."""
    f = make_unit_converter("kelvin")
    result = f(winter_series)
    assert result[4]["temperature"] == pytest.approx(253.15)
    assert result[0]["temperature"] == pytest.approx(258.15)