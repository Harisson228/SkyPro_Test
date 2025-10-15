#src/processing.py
from datetime import datetime

def sort_by_date(transactions: list, reverse=True):
    """
    Сортирует список транзакций по дате.

    Параметры:
    transactions (list): Список словарей-транзакций.
    reverse (bool): Порядок сортировки (True — по убыванию, False — по возрастанию).

    Возвращает:
    list: Отсортированный список словарей-транзакций.
    """
    sorted_transactions = sorted(
        transactions,
        key=lambda x: datetime.fromisoformat(x['date']),
        reverse=reverse
    )
    return sorted_transactions

def filter_by_state(transactions: list, state='EXECUTED'):
    """
    Фильтрует список транзакций по заданному состоянию.

    Параметры:
    transactions (list): Список словарей-транзакций.
    state (str): Значение фильтра (по умолчанию EXECUTED).

    Возвращает:
    list: Новый список словарей, соответствующий фильтру.
    """
    filtered_transactions = [
        transaction for transaction in transactions
        if transaction.get('state', '') == state
    ]
    return filtered_transactions