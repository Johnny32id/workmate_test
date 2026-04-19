"""Базовый контракт отчёта."""

from collections.abc import Sequence
from typing import Protocol

from youtube_stats.models import VideoRow


class Report(Protocol):
    """Отчёт по списку видео: фильтрация, агрегация, сортировка."""

    def build(self, rows: Sequence[VideoRow]) -> list[tuple[str, float, float]]:
        """Формирует табличные строки для вывода.

        Args:
            rows: Все загруженные видео.

        Returns:
            Строки таблицы: кортежи ``(title, ctr, retention_rate)``.
        """
        ...
