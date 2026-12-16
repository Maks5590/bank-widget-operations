# Виджет «Операции по счетам»

Проект реализует виджет для личного кабинета клиента банка, который показывает последние 5 успешных банковских операций.

## Структура проекта
- `src/masks.py` — маскировка карт и счетов
- `src/widget.py` — форматирование данных
- `src/processing.py` — фильтрация и сортировка
- `src/main.py` — точка входа
- `tests/test_all.py` — тесты

## Установка и запуск

```bash
python -m venv venv
source venv/bin/activate  # для Windows: venv\Scripts\activate
pip install -r requirements.txt
python -m src.main
