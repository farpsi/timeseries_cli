"""Тесты настройки логирования."""
import logging
from pathlib import Path

from src.ts_processor.logger import setup_logging


def test_setup_logging_creates_file_handler(tmp_path):
    log_file = tmp_path / "app.log"
    logger = setup_logging(log_file=str(log_file))
    logger.info("hello")
    for h in logger.handlers:
        h.flush()
    assert log_file.exists()
    assert "hello" in log_file.read_text(encoding="utf-8")


def test_setup_logging_verbose_sets_debug(tmp_path):
    logger = setup_logging(log_file=str(tmp_path / "a.log"), verbose=True)
    # консольный handler должен быть на DEBUG
    levels = [h.level for h in logger.handlers]
    assert logging.DEBUG in levels