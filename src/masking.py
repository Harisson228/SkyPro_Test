# src/masking.py
import re
from src.constants import ACCOUNT_MIN_LENGTH, MAX_ACCOUNT_MASKED_DIGITS


def validate_input(input_str: str) -> None:
    """
    Проверяет, является ли введённая строка валидной (числа и длина)
    """
    pattern = r'^\d+$'
    if not re.match(pattern, input_str):
        raise ValueError("Введённый номер содержит недопустимые символы")


def get_mask_card_number(card_number: str) -> str:
    """
    Формирует маску для номера карты.
    Формат: XXXX XX** **** XXXX
    """
    validate_input(card_number)
    if len(card_number) != 16:
        raise ValueError("Номер карты должен быть длиной 16 цифр.")

    parts = [
        card_number[:4],
        card_number[4:6] + "**",
        "****",
        card_number[-4:]
    ]

    return " ".join(parts)


def get_mask_account(account_number: str) -> str:
    """
    Формирует маску для номера счёта.
    Формат: **XX (где XX - последние 2 цифры)
    """
    validate_input(account_number)
    if len(account_number) < ACCOUNT_MIN_LENGTH or len(account_number) > MAX_ACCOUNT_MASKED_DIGITS:
        raise ValueError(
            f"Номер счёта должен быть длиной от {ACCOUNT_MIN_LENGTH} до {MAX_ACCOUNT_MASKED_DIGITS} цифр."
        )

    # Показываем только последние 2 цифры
    visible_digits = 2
    if len(account_number) <= visible_digits:
        return account_number

    masked_part = "**"
    last_digits = account_number[-visible_digits:]

    return f"{masked_part}{last_digits}"
