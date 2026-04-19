"""Модели входных данных."""

from dataclasses import dataclass


@dataclass(slots=True, frozen=True)
class VideoRow:
    """Строка метрик одного видео из CSV.

    Attributes:
        title: Название видео.
        ctr: Click-through rate в процентах.
        retention_rate: Средний процент досмотра.
    """

    title: str
    ctr: float
    retention_rate: float
