"""Интеграционные тесты CLI."""

from collections.abc import Callable
from pathlib import Path

import pytest

from main import main


def test_main_stats_files_prints_grid(repo_root: Path, capsys: pytest.CaptureFixture[str]) -> None:
    """Входные CSV из корня проекта: успешный вывод таблицы ``grid``."""
    stats1 = repo_root / "stats1.csv"
    stats2 = repo_root / "stats2.csv"
    code = main(
        [
            "--files",
            str(stats1),
            str(stats2),
            "--report",
            "clickbait",
        ]
    )
    assert code == 0
    out = capsys.readouterr().out
    assert "Секрет который скрывают тимлиды" in out
    assert "retention_rate" in out
    first_line = out.strip().splitlines()[0]
    assert first_line.startswith("+")


def test_main_missing_file_returns_one(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    """Несуществующий файл: код 1 и сообщение в stderr."""
    missing = tmp_path / "missing.csv"
    code = main(
        [
            "--files",
            str(missing),
            "--report",
            "clickbait",
        ]
    )
    assert code == 1
    assert "не найден" in capsys.readouterr().err


def test_main_load_error_returns_one(
    write_stats_csv: Callable[[str, list[str]], Path],
    capsys: pytest.CaptureFixture[str],
) -> None:
    """Ошибка разбора CSV: код 1, текст в stderr."""
    bad = write_stats_csv(
        "bad.csv",
        [
            "title,ctr,retention_rate",
            "t,xx,30",
        ],
    )
    code = main(
        [
            "--files",
            str(bad),
            "--report",
            "clickbait",
        ]
    )
    assert code == 1
    assert "некорректные числа" in capsys.readouterr().err


def test_main_unknown_report_exits(repo_root: Path) -> None:
    """Неизвестный ``--report``: стандартное поведение argparse."""
    stats1 = repo_root / "stats1.csv"
    with pytest.raises(SystemExit):
        main(["--files", str(stats1), "--report", "no-such-report"])
