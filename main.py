#!/usr/bin/env python3
"""Точка входа CLI: загрузка CSV и вывод отчёта в консоль."""

import argparse
import sys
from pathlib import Path

from tabulate import tabulate

from youtube_stats.loading import load_videos
from youtube_stats.registry import REPORT_CHOICES, REPORTS


def _parse_args(argv: list[str] | None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Отчёты по метрикам YouTube из CSV",
    )
    parser.add_argument(
        "--files",
        nargs="+",
        required=True,
        metavar="PATH",
        help="Один или несколько CSV с колонками title, ctr, retention_rate",
    )
    parser.add_argument(
        "--report",
        required=True,
        choices=REPORT_CHOICES,
        help="Имя отчёта",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    """Парсит аргументы, строит отчёт, печатает таблицу в stdout.

    Args:
        argv: Аргументы командной строки (по умолчанию ``sys.argv[1:]``).

    Returns:
        Код выхода процесса (0 при успехе).
    """
    args = _parse_args(argv)
    paths = [Path(path) for path in args.files]
    for path in paths:
        if not path.is_file():
            print(f"Файл не найден: {path}", file=sys.stderr)
            return 1
    try:
        rows = load_videos(paths)
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    report = REPORTS[args.report]
    table_rows = report.build(rows)
    print(
        tabulate(
            table_rows,
            headers=["title", "ctr", "retention_rate"],
            tablefmt="grid",
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
