# src/masking.py
CARD_NUMBER_MASK_LENGTH = 4   # Длина открытой части номера карты
ACCOUNT_MIN_LENGTH = 12       # Минимальная длина номера счета
MAX_ACCOUNT_MASKED_DIGITS = 18  # Максимальное число скрытых символов для счета
SCREEN_RESOLUTION = (640, 480)  # Размер окна приложения
SOURCE_FILE_PATH = '/docs/source/data.txt'  # Путь к исходному файлу
API_SOURCE_URL = 'https://sky.pro/api/load-data/'  # Адрес API
SYMBOLS_PER_PAGE = 1800     # Число символов на страницу


def get_mask_card_number(card_number: str) -> str:
    """
    Возвращает замаскированную версию номера банковской карты,
    оставляя видимыми первые четыре и последние четыре цифры.

    :param card_number: Строка с номером банковской карты
    :return: Замасированная версия номера карты
    """
    return f"{card_number[:4]} {'*' * 4} {'*' * 4} {card_number[-4:]}"


def get_mask_account(account_number: str) -> str:
    """
    Маска банковского счета, скрывающая всё кроме последних четырех цифр.

    :param account_number: Строка с номером банковского счета
    :return: Замасированная версия номера счета вида **** **** **** XXXX
    """
    if len(account_number) >= 12:
        # Формируем 3 группы по 4 звезды и добавляем последние 4 цифры
        masked_part = "**** **** **** "
        last_four_digits = account_number[-4:]
        return masked_part + last_four_digits
    else:
        raise ValueError("Номер счёта должен быть длиной минимум 12 цифр.")
