def get_mask_card_number(card_number: str) -> str:
    digits = "".join(ch for ch in card_number if ch.isdigit())
    return f"{digits[:4]} {digits[4:6]}** **** {digits[12:]}"

def get_mask_account(account_number: str) -> str:
    digits = "".join(ch for ch in account_number if ch.isdigit())
    return f"**{digits[-4:]}"
