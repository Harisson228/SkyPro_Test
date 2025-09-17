import os
import sys
import unittest

from src.masking import get_mask_account, get_mask_card_number

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))


class TestMaskFunctions(unittest.TestCase):
    def test_get_mask_card_number(self) -> None:
        result = get_mask_card_number("1234567890123456")
        expected_result = "1234 **** **** 3456"
        self.assertEqual(result, expected_result)

    def test_get_mask_account(self) -> None:
        result = get_mask_account("12345678901234567890")
        expected_result = "**** **** **** 7890"
        self.assertEqual(result, expected_result)


if __name__ == "__main__":
    unittest.main()
