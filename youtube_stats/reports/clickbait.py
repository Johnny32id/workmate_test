"""Отчёт: кликбейтные видео (высокий CTR и низкое удержание)."""

from collections.abc import Sequence

from youtube_stats.models import VideoRow


class ClickbaitReport:
    """Видео с ``ctr > 15`` и ``retention_rate < 40``, сортировка по ``ctr`` по убыванию."""

    def build(self, rows: Sequence[VideoRow]) -> list[tuple[str, float, float]]:
        """См. базовый контракт ``Report.build``."""
        filtered = [row for row in rows if row.ctr > 15 and row.retention_rate < 40]
        filtered.sort(key=lambda row: row.ctr, reverse=True)
        return [(row.title, row.ctr, row.retention_rate) for row in filtered]
