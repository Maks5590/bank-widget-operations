from datetime import datetime


def filter_by_state(operations: list, state: str = "EXECUTED") -> list:
    """Фильтрует операции по статусу"""
    return [op for op in operations if op.get("state") == state]


def sort_by_date(operations: list, reverse: bool = True) -> list:
    """Сортирует операции по дате (от новых к старым)"""
    return sorted(
        operations,
        key=lambda x: x.get("date", "1970-01-01T00:00:00"),
        reverse=reverse
    )
