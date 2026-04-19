# CLI отчётов по метрикам YouTube (CSV)

Чтение одного или нескольких CSV с метриками видео и вывод отчёта в консоль (таблица).

## Требования

- Python 3.12+
- [uv](https://docs.astral.sh/uv/)

## Установка

Из корня проекта:

```bash
uv sync --group dev
```

Минимальная установка (только зависимости из `[project]`):

```bash
uv sync
```

## Запуск

Пример с двумя CSV в текущем каталоге (в корне проекта лежат `stats1.csv` и `stats2.csv`):

```bash
uv run python main.py --files stats1.csv stats2.csv --report clickbait
```

Пример запуска и вывода в терминале:

![uv run python main.py --files stats1.csv stats2.csv --report clickbait](docs/run-example.png)

## Тесты и качество кода

```bash
uv run pytest
uv run ruff check .
uv run black --check .
```

Порядок импортов проверяется правилами `I` в ruff (`ruff check --fix .`).

Автоформатирование:

```bash
uv run black .
uv run ruff check --fix .
```

## Параметры CLI

| Параметр   | Описание |
|-----------|----------|
| `--files` | Один или несколько путей к CSV с колонками `title`, `ctr`, `retention_rate` |
| `--report` | Имя отчёта: `clickbait` (CTR > 15 и удержание < 40, сортировка по CTR по убыванию) |
