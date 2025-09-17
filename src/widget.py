from typing import Optional
from src.masking import get_mask_card_number, get_mask_account
from datetime import datetime

def mask_account_card(info: str) -> str:
    # Парсим входящую строку, предполагая два элемента (название и номер)
    parts = info.split(' ')

    # Проверяем валидность входящей строки
    if len(parts) != 2 or not all(part.strip() for part in parts):
        raise ValueError("Invalid format of input string")

    _, number = parts

    # Проверяем, является ли номер численным значением
    try:
        int(number)
    except ValueError:
        raise ValueError("Account/card number must be numeric")

    # Применяем соответствующую маску
    if len(number) > 12:
        return get_mask_card_number(number)
    else:
        return get_mask_account(number)


def get_date(iso_string: str) -> str:
    # Конвертируем строку в объект datetime
    dt = datetime.fromisoformat(iso_string[:-7])

    # Форматируем дату
    return dt.strftime("%d.%m.%Y")
