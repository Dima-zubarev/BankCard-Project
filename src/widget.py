from .masks import get_mask_card_number, get_mask_account
from datetime import datetime


def mask_account_card(data: str) -> str:
    """
    Маскирует номер карты или счёта в зависимости от типа.

    Функция анализирует входную строку:
    - если строка начинается с «Счёт », извлекает номер счёта и применяет маскировку;
    - в противном случае считает строку номером карты (последние 16 символов),
      применяет маскировку и сохраняет префикс (например, «Кредитная карта»).

    Args:
        data (str): строка с номером карты или счёта (например, «Счёт 1234567890123456»
                    или «Кредитная карта 4276123456789012»).

    Returns:
        str: строка с замаскированным номером (например, «Счёт **1234»
             или «Кредитная карта 4276 12** **** 9012»).

    Raises:
        ValueError: если номер карты содержит нецифровые символы
                   или строка не соответствует ожидаемому формату.

    Examples:
        >>> mask_account_card("Счёт 1234567890123456")
        'Счёт **3456'
        >>> mask_account_card("Кредитная карта 4276123456789012")
        'Кредитная карта 4276 12** **** 9012'
    """
    if data.startswith("Счёт "):
        try:
            account_number = data.split(" ", 1)[1]
            masked_number = get_mask_account(int(account_number))
            return f"Счёт {masked_number}"
        except (ValueError, IndexError) as e:
            raise ValueError(f"Некорректный формат счёта: {data}") from e
    else:
        # Извлекаем последние 16 символов как номер карты
        card_number_str = data[-16:]
        card_type = data[:-16].strip()

        if not card_number_str.isdigit():
            raise ValueError(f"Номер карты должен содержать только цифры: {card_number_str}")

        if len(card_number_str) != 16:
            raise ValueError(f"Номер карты должен быть длиной 16 символов: {card_number_str}")

        masked_number = get_mask_card_number(int(card_number_str))
        return f"{card_type} {masked_number}"


def get_date(date_str: str) -> str:
    """
    Преобразует строку с датой в формат ДД.ММ.ГГГГ.

    Поддерживает строки в формате ISO (например, «2024-03-11T02:26:18.671407»)
    и заменяет суффикс «Z» на «+00:00» для корректного парсинга UTC.

    Args:
        date_str (str): строка с датой в формате ISO (например, «2024-03-11T02:26:18.671407»).

    Returns:
        str: дата в формате «ДД.ММ.ГГГГ» (например, «11.03.2024»).

    Raises:
        ValueError: если строка не может быть преобразована в дату.

    Examples:
        >>> get_date("2024-03-11T02:26:18.671407")
        '11.03.2024'
        >>> get_date("2024-03-11Z")
        '11.03.2024'
    """
    try:
        dt = datetime.fromisoformat(date_str.replace("Z", "+00:00"))
        return dt.strftime("%d.%m.%Y")
    except ValueError as e:
        raise ValueError(f"Некорректный формат даты: {date_str}") from e
