"""Пакет обработки временных рядов температур."""
from .logger import setup_logging
from .analyzers.analyzer import TemperatureSeries
from .pipeline.processor import Pipeline
from .factories.transformers import (
    make_threshold_filter, make_time_window_filter,
    make_moving_average, make_unit_converter,
)
from .decorators.tools import log_calls, count_calls, cache_result, measure_time

__version__ = "0.1.0"

__all__ = [
    "setup_logging", "TemperatureSeries", "Pipeline",
    "make_threshold_filter", "make_time_window_filter",
    "make_moving_average", "make_unit_converter",
    "log_calls", "count_calls", "cache_result", "measure_time",
]