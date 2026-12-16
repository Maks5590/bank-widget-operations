import pytest
from src.masks import get_mask_account, get_mask_card_number
from src.widget import get_date, mask_account_card
from src.processing import filter_by_state, sort_by_date


def test_get_mask_card_number():
    assert get_mask_card_number("Maestro 1596837868705199") == "1596 83** **** 5199"
    assert get_mask_card_number("Visa Platinum 7000792289606361") == "7000 79** **** 6361"


def test_get_mask_account():
    assert get_mask_account("Счет 64686473678894779589") == "**9589"
    assert get_mask_account("Счет 41421565395719379638") == "**9638"


def test_get_date():
    assert get_date("2019-08-26T10:50:58.294041") == "26.08.2019"
    assert get_date("2018-10-14T08:20:15.312000") == "14.10.2018"


def test_mask_account_card_visa():
    assert mask_account_card("Visa Platinum 7000792289606361") == "Visa Platinum 7000 79** **** 6361"


def test_mask_account_card_maestro():
    assert mask_account_card("Maestro 1596837868705199") == "Maestro 1596 83** **** 5199"


def test_mask_account_card_account():
    assert mask_account_card("Счет 64686473678894779589") == "Счет **9589"


def test_mask_account_card_empty():
    assert mask_account_card("") == ""


def test_filter_by_state():
    sample = [
        {"id": 1, "date": "2019-01-01T10:00:00", "state": "EXECUTED"},
        {"id": 2, "date": "2019-03-01T10:00:00", "state": "CANCELED"},
        {"id": 3, "date": "2019-02-01T10:00:00", "state": "EXECUTED"},
    ]
    result = filter_by_state(sample, "EXECUTED")
    assert len(result) == 2
    assert all(op["state"] == "EXECUTED" for op in result)


def test_filter_by_state_canceled():
    sample = [
        {"id": 1, "state": "EXECUTED"},
        {"id": 2, "state": "CANCELED"},
    ]
    result = filter_by_state(sample, "CANCELED")
    assert len(result) == 1
    assert result[0]["id"] == 2


def test_sort_by_date_desc():
    sample = [
        {"id": 1, "date": "2019-01-01T10:00:00"},
        {"id": 2, "date": "2019-03-01T10:00:00"},
        {"id": 3, "date": "2019-02-01T10:00:00"},
    ]
    result = sort_by_date(sample, reverse=True)
    assert result[0]["id"] == 2
    assert result[1]["id"] == 3
    assert result[2]["id"] == 1


def test_sort_by_date_asc():
    sample = [
        {"id": 1, "date": "2019-01-01T10:00:00"},
        {"id": 2, "date": "2019-03-01T10:00:00"},
    ]
    result = sort_by_date(sample, reverse=False)
    assert result[0]["id"] == 1
    assert result[1]["id"] == 2
