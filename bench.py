"""Микробенчмарки ключевых функций через timeit."""
import timeit
from datetime import datetime, timedelta

# --- данные для замеров (создаются один раз) ---
BASE = datetime(2026, 12, 3)
DATA = [
    {
        "timestamp": (BASE + timedelta(hours=i)).isoformat(),
        "temperature": (i % 50) * 0.5 - 12.0,
    }
    for i in range(5000)
]

# --- импорты вынесены в setup, чтобы не попадали в замер ---
SETUP = """
from datetime import datetime, timedelta
BASE = datetime(2026, 12, 3)
DATA = [
    {"timestamp": (BASE + timedelta(hours=i)).isoformat(),
     "temperature": (i % 50) * 0.5 - 12.0}
    for i in range(5000)
]
from src.ts_processor.factories.transformers import (
    make_threshold_filter, make_moving_average, make_unit_converter,
)
from src.ts_processor.analyzers.analyzer import TemperatureSeries
from src.ts_processor.pipeline.processor import Pipeline

mv = make_moving_average(50)
thr = make_threshold_filter(-10.0, 10.0)
unit = make_unit_converter("fahrenheit")
series = TemperatureSeries(DATA)
pipe = Pipeline([make_threshold_filter(-10.0, 10.0), make_moving_average(10)])
"""


def bench(label: str, stmt: str, number: int = 20, repeat: int = 3) -> float:
    """Замеряет stmt, возвращает лучшее время в миллисекундах."""
    times = timeit.repeat(stmt, setup=SETUP, number=number, repeat=repeat)
    best_ms = min(times) / number * 1000
    print(f"{label:<38} {best_ms:8.3f} ms/вызов")
    return best_ms


if __name__ == "__main__":
    print(f"Длина ряда: 5000 точек, окно среднего: 50")
    print("-" * 60)
    bench("moving_average (окно 50)",        "mv(DATA)")
    bench("threshold_filter [-10, 10]",      "thr(DATA)")
    bench("unit_converter -> fahrenheit",    "unit(DATA)")
    bench("stats (min/max/mean)",            "series.stats()")
    bench("Pipeline: filter + moving_avg",   "pipe.run(DATA)")