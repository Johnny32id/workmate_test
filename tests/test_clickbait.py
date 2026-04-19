"""Тесты загрузки CSV и отчёта clickbait."""

from collections.abc import Callable
from pathlib import Path

import pytest

from youtube_stats.loading import load_videos
from youtube_stats.models import VideoRow
from youtube_stats.reports.clickbait import ClickbaitReport


@pytest.mark.parametrize(
    ("ctr", "retention_rate", "included"),
    [
        (15.0, 30.0, False),
        (15.01, 30.0, True),
        (20.0, 40.0, False),
        (20.0, 39.9, True),
    ],
)
def test_clickbait_filters_thresholds(ctr: float, retention_rate: float, included: bool) -> None:
    """Границы условий: ``ctr > 15`` и ``retention_rate < 40`` (строгие)."""
    report = ClickbaitReport()
    rows = [VideoRow(title="t", ctr=ctr, retention_rate=retention_rate)]
    result = report.build(rows)
    if included:
        assert result == [("t", ctr, retention_rate)]
    else:
        assert result == []


def test_clickbait_sort_by_ctr_desc() -> None:
    """Сортировка по убыванию ``ctr``."""
    report = ClickbaitReport()
    rows = [
        VideoRow(title="low", ctr=16.0, retention_rate=30.0),
        VideoRow(title="high", ctr=22.0, retention_rate=25.0),
    ]
    titles = [t for t, _, _ in report.build(rows)]
    assert titles == ["high", "low"]


def test_clickbait_stable_order_equal_ctr() -> None:
    """При равном ``ctr`` сохраняется относительный порядок (стабильная сортировка)."""
    report = ClickbaitReport()
    rows = [
        VideoRow(title="first", ctr=20.0, retention_rate=30.0),
        VideoRow(title="second", ctr=20.0, retention_rate=25.0),
    ]
    titles = [t for t, _, _ in report.build(rows)]
    assert titles == ["first", "second"]


def test_load_videos_concatenates_files_in_order(
    write_stats_csv: Callable[[str, list[str]], Path],
) -> None:
    """Несколько файлов дают один список: сначала все строки первого, затем второго."""
    first = write_stats_csv(
        "a.csv",
        [
            "title,ctr,retention_rate,views",
            "A,20,30,1",
        ],
    )
    second = write_stats_csv(
        "b.csv",
        [
            "title,ctr,retention_rate,views",
            "B,18,35,2",
        ],
    )
    rows = load_videos([first, second])
    assert [r.title for r in rows] == ["A", "B"]


def test_load_videos_rejects_missing_columns(
    write_stats_csv: Callable[[str, list[str]], Path],
) -> None:
    """Без обязательных колонок — ``ValueError`` с перечислением."""
    path = write_stats_csv(
        "bad.csv",
        [
            "title,views",
            "x,1",
        ],
    )
    with pytest.raises(ValueError, match="ctr"):
        load_videos([path])


def test_load_videos_rejects_bad_numbers(
    write_stats_csv: Callable[[str, list[str]], Path],
) -> None:
    """Нечисловые ``ctr``/``retention_rate`` дают понятную ошибку."""
    path = write_stats_csv(
        "bad.csv",
        [
            "title,ctr,retention_rate",
            "t,not-a-number,30",
        ],
    )
    with pytest.raises(ValueError, match="некорректные числа"):
        load_videos([path])
