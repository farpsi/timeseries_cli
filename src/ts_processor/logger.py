"""Настройка логирования для пакета ts_processor"""

import logging
from pathlib import Path

def setup_logging(log_file: str = "data/app.log", verbose: bool = False) -> logging.Logger:
    """ Настраивает логгер с выводом в консоль и файл"""
    Path(log_file).parent.mkdir(parents=True, exist_ok = True)
    level = logging.DEBUG if verbose else logging.INFO

    logger = logging.getLogger('ts_processor')
    logger.setLevel(logging.DEBUG)
    logger.handlers.clear()

    fmt = logging.Formatter("%(asctime)s [%(levelname)s] %(name)s: %(message)s")

    console = logging.StreamHandler()
    console.setLevel(level)
    console.setFormatter(fmt)

    file_handler = logging.FileHandler(log_file, mode="a", encoding="utf-8")
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(fmt)

    logger.addHandler(console)
    logger.addHandler(file_handler)
    return logger