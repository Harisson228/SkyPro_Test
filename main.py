# main.py
from src.masking import get_mask_account, get_mask_card_number


def main():
    card_number = input("Enter your card number: ")
    print(f"MASKED CARD NUMBER: {get_mask_card_number(card_number)}")

    account_number = input("Enter your account number: ")
    print(f"MASKED ACCOUNT NUMBER: {get_mask_account(account_number)}")


if __name__ == "__main__":
    main()
