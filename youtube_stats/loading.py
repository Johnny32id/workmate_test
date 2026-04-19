"""Загрузка строк видео из CSV-файлов."""

import csv
from collections.abc import Sequence
from pathlib import Path

from youtube_stats.models import VideoRow

REQUIRED_COLUMNS: frozenset[str] = frozenset({"title", "ctr", "retention_rate"})


def load_videos(paths: Sequence[Path]) -> list[VideoRow]:
    """Читает все указанные CSV и возвращает объединённый список строк.

    Args:
        paths: Пути к CSV с заголовком и колонками ``title``, ``ctr``,
            ``retention_rate`` (дополнительные колонки допускаются).

    Returns:
        Список ``VideoRow`` в порядке: файл за файлом, строка за строкой.

    Raises:
        ValueError: Пустой файл, нет нужных колонок или некорректное значение.
    """
    result: list[VideoRow] = []
    for path in paths:
        result.extend(_load_file(path))
    return result


def _load_file(path: Path) -> list[VideoRow]:
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames is None:
            msg = f"Файл без заголовка: {path}"
            raise ValueError(msg)
        fields = {name.strip() for name in reader.fieldnames if name is not None}
        missing = REQUIRED_COLUMNS - fields
        if missing:
            listed = ", ".join(sorted(missing))
            msg = f"В файле {path} отсутствуют колонки: {listed}"
            raise ValueError(msg)
        rows: list[VideoRow] = []
        for index, raw in enumerate(reader, start=2):
            rows.append(_parse_row(path, index, raw))
        return rows


def _parse_row(path: Path, line_no: int, raw: dict[str, str | None]) -> VideoRow:
    title = (raw.get("title") or "").strip()
    if not title:
        msg = f"{path}:{line_no}: пустое поле title"
        raise ValueError(msg)
    ctr_raw = (raw.get("ctr") or "").strip()
    retention_raw = (raw.get("retention_rate") or "").strip()
    try:
        ctr = float(ctr_raw)
        retention_rate = float(retention_raw)
    except ValueError as exc:
        msg = f"{path}:{line_no}: некорректные числа ctr/retention_rate"
        raise ValueError(msg) from exc
    return VideoRow(title=title, ctr=ctr, retention_rate=retention_rate)
