from src.masks import get_mask_account
from src.masks import get_mask_card_number

if __name__ == "__main__":
    # Пример маскировки карты
    card = 7000792289606361
    masked_card = get_mask_card_number(card)
    print(f"Карта: {masked_card}")

    # Пример маскировки счета
    account = 73654108430135874305
    masked_account = get_mask_account(account)
    print(f"Счет: {masked_account}")
