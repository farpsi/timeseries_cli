"""Точка входа CLI."""
import argparse
import json
import sys
from pathlib import Path

from src.ts_processor import (
    setup_logging, TemperatureSeries, Pipeline,
    make_threshold_filter, make_time_window_filter,
    make_moving_average, make_unit_converter,
)


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Обработчик временных рядов температур")
    p.add_argument("--input", required=True, help="Путь к входному JSON")
    p.add_argument("--output", required=True, help="Путь к выходному JSON")
    p.add_argument("--mode", required=True, choices=["process", "analyze", "stats"],
                   help="Режим работы")
    p.add_argument("--verbose", action="store_true", help="Подробный лог (DEBUG)")
    # специфичные аргументы
    p.add_argument("--min-temp", type=float, default=-100.0, help="Нижний порог температуры")
    p.add_argument("--max-temp", type=float, default=100.0, help="Верхний порог температуры")
    p.add_argument("--window", type=int, default=3, help="Окно скользящего среднего")
    p.add_argument("--unit", choices=["celsius", "fahrenheit", "kelvin"], default="celsius",
                   help="Единица измерения")
    return p


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    logger = setup_logging(verbose=args.verbose)

    input_path = Path(args.input)
    if not input_path.exists():
        logger.error("Входной файл не найден: %s", input_path)
        return 1

    try:
        series = TemperatureSeries.from_json(str(input_path))
    except (json.JSONDecodeError, KeyError) as e:
        logger.error("Ошибка чтения данных: %s", e)
        return 2

    for p in data:
        if "timestamp" not in p or "temperature" not in p:
            raise ValueError("missing 'timestamp' or 'temperature'")

    try:
        out_path.write_text(json.dumps(result, indent-2, ensure_ascii=False), encoding="utf-8")
    except OSError as e:
        logger.error("Ошибка записи в %s: %s", out_path, e)
        return 3

    if len(series) == 0:
        logger.error("Пустой входной файл")
        return 2

    if args.mode == "stats":
        result = series.stats()
    elif args.mode == "analyze":
        result = {
            "series": series.stats(),
            "moving_avg": list(Pipeline([make_moving_average(args.window)]).run(list(series))),
        }
    else:  # process
        pipeline = Pipeline([
            make_threshold_filter(args.min_temp, args.max_temp),
            make_time_window_filter("0000", "9999"),
        ])
        if args.unit != "celsius":
            pipeline.add(make_unit_converter(args.unit))
        result = pipeline.run(list(series))

    out_path = Path(args.output)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
    logger.info("Результат записан в %s", out_path)
    return 0


if __name__ == "__main__":
    sys.exit(main())