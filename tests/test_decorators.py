"""Тесты декораторов."""
import pytest

from src.ts_processor.decorators.tools import (
    log_calls,
    count_calls,
    cache_result,
    measure_time,
)


def test_log_calls_preserves_metadata():
    @log_calls
    def foo():
        """docstring"""
        return 42

    assert foo.__name__ == "foo"
    assert foo.__doc__ == "docstring"
    assert foo() == 42


def test_count_calls_increments():
    @count_calls
    def foo(x):
        return x

    assert foo.calls == 0
    foo(1)
    foo(2)
    assert foo.calls == 2


def test_cache_result_caches():
    calls = {"n": 0}

    @cache_result
    def slow(x):
        calls["n"] += 1
        return x * 2

    assert slow(5) == 10
    assert slow(5) == 10          # из кэша
    assert calls["n"] == 1


def test_cache_result_different_args_not_cached():
    calls = {"n": 0}

    @cache_result
    def slow(x):
        calls["n"] += 1
        return x

    slow(1)
    slow(2)
    assert calls["n"] == 2


def test_measure_time_returns_value():
    @measure_time
    def foo():
        return "ok"

    assert foo() == "ok"