# lch-study

Небольшой учебный проект на `LangChain` с современной организацией Python-приложения.

Целевая версия Python: `3.14`.

## Структура

```text
.
├── main.py
├── pyproject.toml
└── src/
    └── lch_study/
        ├── api.py
        ├── app.py
        ├── config.py
        ├── llm.py
        ├── prompts/
        │   ├── __init__.py
        │   └── system.py
        └── __init__.py
```

## Что здесь уже оформлено

- `src`-layout вместо single-file скрипта
- отдельная точка входа `main()`
- конфигурация через переменные окружения
- выделенный модуль для создания LLM-клиента
- отдельный слой для хранения промптов
- FastAPI endpoint для HTTP-доступа
- CLI entrypoint через `pyproject.toml`

## Переменные окружения

Создайте `.env` со значениями:

```env
OPENAI_API_KEY=your_api_key
OPENAI_BASE_URL=https://polza.ai/api/v1
OPENAI_MODEL=gpt-4o-mini
```

## Запуск

Через совместимую обёртку:

```bash
uv run python main.py
```

Через пакет:

```bash
uv run lch-study
```

Через FastAPI:

```bash
uv run uvicorn lch_study.api:app --reload
```

После запуска endpoint будет доступен по адресу `GET /test`.

## Идея дальнейшего роста

Следующим шагом сюда удобно добавлять:

- `tests/` для unit/integration тестов
- `logging` вместо простого `print`
- отдельный слой для prompt templates и chains

Сейчас базовый промпт хранится в `src/lch_study/prompts/system.py`.
