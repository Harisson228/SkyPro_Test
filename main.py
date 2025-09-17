from src.widget import mask_account_card, get_date

def main():
    # Список примеров данных
    data = [
        "Visa Platinum 7000792289606361",
        "Счет 73654108430135874305",
        "Maestro 7000792289606361",
        "2024-03-11T02:26:18.671407"
    ]

    # Проходим по каждому элементу списка
    for item in data:
        if "T" in item:  # Дата в ISO формате имеет символ "T"
            print(get_date(item))  # Получаем дату
        else:
            print(mask_account_card(item))  # Маскируем карту/счёт

if __name__ == "__main__":
    main()
