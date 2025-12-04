from .masks import get_mask_card_number, get_mask_account

def mask_account_card(data: str) -> str:
    """
    Функция для маскировки номера карты или счёта в зависимости от входных данных.
    Если строка начинается со слова "Счет", то маскируется счёт.
    Иначе считается, что это данные карты.
    """
    if data.startswith("Счет "):
        parts = data.split(" ", 1)
        account_number = int(parts[1])  # преобразуем в int, как требует функция
        masked_number = get_mask_account(account_number)
        return f"Счет {masked_number}"
    else:
        parts = data.split(" ", 1)
        card_type = parts[0]
        card_number = int(parts[1])  # преобразуем в int, как требует функция
        masked_number = get_mask_card_number(card_number)
        return f"{card_type} {masked_number}"

from datetime import datetime

def get_date(date_str: str) -> str:
    """
    Преобразует строку с датой в формате '2024-03-11T02:26:18.671407' в формат 'ДД.ММ.ГГГГ'.

    Args:
        date_str (str): Строка с датой в формате ISO (например, '2024-03-11T02:26:18.671407').

    Returns:
        str: Дата в формате 'ДД.ММ.ГГГГ' (например, '11.03.2024').
    """
    dt = datetime.fromisoformat(date_str.replace('Z', '+00:00'))
    return dt.strftime('%d.%m.%Y')