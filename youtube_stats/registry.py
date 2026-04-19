"""Реестр отчётов по имени CLI-параметра ``--report``."""

from youtube_stats.reports.base import Report
from youtube_stats.reports.clickbait import ClickbaitReport

REPORTS: dict[str, Report] = {
    "clickbait": ClickbaitReport(),
}

REPORT_CHOICES: tuple[str, ...] = tuple(sorted(REPORTS))
