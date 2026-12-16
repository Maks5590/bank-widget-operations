import json
import os
from src.processing import filter_by_state, sort_by_date
from src.widget import get_date, mask_account_card


def load_operations(filepath: str) -> list:
    """Загружает операции из JSON файла"""
    with open(filepath, "r", encoding="utf-8") as file:
        return json.load(file)


def format_operation(op: dict) -> str:
    """Форматирует одну операцию для вывода"""
    date = get_date(op["date"])
    description = op.get("description", "")
    source = mask_account_card(op.get("from", ""))
    destination = mask_account_card(op["to"])
    amount = op["operationAmount"]["amount"]
    currency = op["operationAmount"]["currency"]["name"]
    
    if source:
        return f"{date} {description}\n{source} -> {destination}\n{amount} {currency}"
    return f"{date} {description}\n{destination}\n{amount} {currency}"


def main():
    """Главная функция"""
    filepath = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "operations.json")
    operations = load_operations(filepath)
    executed = filter_by_state(operations, "EXECUTED")
    sorted_ops = sort_by_date(executed, reverse=True)
    top_5 = sorted_ops[:5]
    
    for i, op in enumerate(top_5):
        print(format_operation(op))
        if i < len(top_5) - 1:
            print()


if __name__ == "__main__":
    main()
