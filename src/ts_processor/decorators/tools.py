"""Декораторы: логирование, подсчёт вызовов, кэш, замер времени """
import functools
import logging
import time

logger = logging.getLogger("ts_processor")

def log_calls(func):
    """ информация о каждом вызове функции """
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        logger.debug("Вызов %s(args=%s, kwargs=%s)", func.__name__, args, kwargs)
        result = func(*args, **kwargs)
        logger.debug("%s вернул %r", func.__name__, result)
        return result
    return wrapper

def count_calls(func):
    """ Счётчик вызовов """
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.calls += 1
        return func(*args, **kwargs)
    wrapper.calls = 0
    return wrapper

def cache_result(func):
    """Кэширует результат по аргументам """
    cache = {}
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        key = (args, tuple(sorted(kwargs.items())))
        if key not in cache:
            cache[key] = func(*args, **kwargs)
        return cache[key]

    wrapper.cache = cache
    return wrapper

def measure_time(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        logger.info("%s выполнен %.6f сек", func.__name__, elapsed)
        return result
    return wrapper
