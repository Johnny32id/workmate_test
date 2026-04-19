"""Общие фикстуры pytest."""

from collections.abc import Callable
from pathlib import Path

import pytest


@pytest.fixture
def write_stats_csv(tmp_path: Path) -> Callable[[str, list[str]], Path]:
    """Пишет UTF-8 CSV в ``tmp_path`` и возвращает путь."""

    def _write(name: str, lines: list[str]) -> Path:
        path = tmp_path / name
        path.write_text("\n".join(lines) + "\n", encoding="utf-8")
        return path

    return _write


@pytest.fixture
def repo_root() -> Path:
    """Корень проекта (родитель каталога ``tests``)."""
    return Path(__file__).resolve().parents[1]
