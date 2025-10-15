#tests/test_masks.py
import os
import sys
import unittest
from src.masking import get_mask_account, get_mask_card_number

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))


class TestMaskFunctions(unittest.TestCase):
    def test_get_mask_account_valid_cases(self) -> None:
        # Проверка стандартных случаев (нормальная работа функции)
        valid_cases = {
            "123456789012": "**12",  # Длина 12 символов
            "1234567890123456": "**56",  # Длина 16 символов
            "123456789012345678": "**78",  # Длина 18 символов
        }

        for number, expected in valid_cases.items():
            result = get_mask_account(number)
            self.assertEqual(result, expected)

    def test_get_mask_account_invalid_cases(self) -> None:
        # Проверка некорректных случаев (возникают исключения)
        too_short_case = "123456789"  # Менее 12 символов
        too_long_case = "12345678901234567890"  # Более 18 символов

        # Проверка исключения для слишком короткого номера
        with self.assertRaises(ValueError):
            get_mask_account(too_short_case)

        # Проверка исключения для слишком длинного номера
        with self.assertRaises(ValueError):
            get_mask_account(too_long_case)

    def test_get_mask_card_number(self) -> None:
        # Обычная проверка для правильной карты
        result = get_mask_card_number("1234567890123456")
        self.assertEqual(result, "1234 56** **** 3456")


if __name__ == '__main__':
    unittest.main()
