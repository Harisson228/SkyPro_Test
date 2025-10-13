# tests/test_processing.py

# tests/test_processing.py

import unittest
from src.processing import filter_by_state, sort_by_date

# Входные данные для проверок
transactions_data = [
    {"id": 1, "date": "2023-01-01T12:00:00Z", "state": "EXECUTED", "amount": 1000},
    {"id": 2, "date": "2023-02-01T12:00:00Z", "state": "PENDING", "amount": 2000},
    {"id": 3, "date": "2023-03-01T12:00:00Z", "state": "EXECUTED", "amount": 3000}
]


class ProcessingTests(unittest.TestCase):
    def test_filter_by_state(self):
        executed_txns = filter_by_state(transactions_data)
        pending_txns = filter_by_state(transactions_data, state="PENDING")

        # Проверяем, что выбираются только выполненные транзакции
        self.assertIn(1, [txn["id"] for txn in executed_txns])  # Проверяем только ID
        self.assertIn(3, [txn["id"] for txn in executed_txns])

        # Проверяем, что выбор ожидания работает
        self.assertIn(2, [txn["id"] for txn in pending_txns])

    def test_sort_by_date(self):
        sorted_txns = sort_by_date(transactions_data)

        # Проверяем, что первая транзакция самая поздняя по дате
        self.assertEqual(sorted_txns[0]["id"], 3)
        self.assertEqual(sorted_txns[1]["id"], 2)
        self.assertEqual(sorted_txns[2]["id"], 1)


if __name__ == "__main__":
    unittest.main()


# Входные данные для проверок
transactions_data = [
    {
        "id": 1,
        "date": "2023-01-01T12:00:00Z",
        "state": "EXECUTED",
        "amount": 1000
    },
    {
        "id": 2,
        "date": "2023-02-01T12:00:00Z",
        "state": "PENDING",
        "amount": 2000
    },
    {
        "id": 3,
        "date": "2023-03-01T12:00:00Z",
        "state": "EXECUTED",
        "amount": 3000
    }
]

