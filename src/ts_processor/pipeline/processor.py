import logging
from typing import Callable

logger = logging.getLogger("ts_processor")

class Pipeline:
    def __init__(self, steps: list[Callable] | None = None):
        self._steps = steps or []

    def add(self, step:Callable) -> "Pipeline":
        self._steps.append(step)
        return self
    def run(self, data: list[dict]) -> list[dict]:
        result = data
        for step in self._steps:
            logger.debug('Шаг конвейера: %s', step.__name__)
            result = step(result)
        return result