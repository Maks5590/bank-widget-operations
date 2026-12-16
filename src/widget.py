from datetime import datetime
from src.masks import get_mask_account, get_mask_card_number


def mask_account_card(info: str) -> str:
    if not info:
        return ""
    if info.startswith("Счет"):
        parts = info.split()
        return f"Счет {get_mask_account(parts[-1])}"
    else:
        parts = info.split()
        return f"{' '.join(parts[:-1])} {get_mask_card_number(parts[-1])}"


def get_date(date_str: str) -> str:
    return datetime.fromisoformat(date_str).strftime("%d.%m.%Y")
