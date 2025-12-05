from .masks import get_mask_card_number, get_mask_account
from datetime import datetime


def mask_account_card(data: str) -> str:
    """
    Маскирует номер карты или счёта в зависимости от типа.
    """
    if data.startswith("Счет "):
        account_number = data.split(" ", 1)[1]
        masked_number = get_mask_account(int(account_number))
        return f"Счет {masked_number}"
    else:
        card_number_str = data[-16:]
        card_type = data[:-16].strip()

        if not card_number_str.isdigit():
            raise ValueError("Номер карты должен содержать только цифры")

        masked_number = get_mask_card_number(int(card_number_str))
        return f"{card_type} {masked_number}"


def get_date(date_str: str) -> str:
    """
    Преобразует строку с датой в формат ДД.ММ.ГГГГ.
    Пример: '2024-03-11T02:26:18.671407' → '11.03.2024'
    """
    dt = datetime.fromisoformat(date_str.replace('Z', '+00:00'))
    return dt.strftime('%d.%m.%Y')
