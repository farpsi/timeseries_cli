import pytest
from src.ts_processor.pipeline.processor import Pipeline
from src.ts_processor.factories.transformers import (
    make_threshold_filter,
    make_moving_average,
    make_unit_converter,
)


def test_pipeline_filter_then_convert(winter_series):
    """Сначала отсекаем тепло (>0), затем переводим в Фаренгейт."""
    p = Pipeline([
        make_threshold_filter(-100.0, 0.0),   # оставит -15, -6.7, -3.7, -20
        make_unit_converter("fahrenheit"),
    ])
    result = p.run(winter_series)
    assert len(result) == 4
    assert all(p["temperature"] <= 32.0 for p in result)  # все ≤ 0°C -> ≤ 32°F


def test_pipeline_moving_average_then_threshold(winter_series):
    """Сглаживаем, затем оставляем только <-5."""
    p = Pipeline([
        make_moving_average(2),
        make_threshold_filter(-100.0, -5.0),
    ])
    result = p.run(winter_series)
    temps = [p["temperature"] for p in result]
    # после сглаживания: -15, -10.85, -5.2, 5.26, -2.89
    # порог <-5 оставляет: -15, -10.85, -5.2
    assert temps == pytest.approx([-15.0, -10.85, -5.2])


def test_pipeline_empty_steps_identity(winter_series):
    assert Pipeline().run(winter_series) == winter_series


def test_pipeline_does_not_mutate_input(winter_series):
    original = [dict(p) for p in winter_series]
    Pipeline([make_unit_converter("kelvin")]).run(winter_series)
    assert winter_series == original