from typing import List, Dict, Optional


def filter_by_state(operations: List[Dict], state: str = 'EXECUTED') -> List[Dict]:
    """
    Фильтрует список операций по состоянию (state).

    :param operations: список словарей с данными об операциях
    :param state: состояние операций для фильтрации (по умолчанию 'EXECUTED')
    :return: новый список словарей, отфильтрованный по состоянию
    """
    return [op for op in operations if op.get('state') == state]


from typing import List, Dict, Optional
from datetime import datetime


def sort_by_date(operations: List[Dict], reverse: bool = True) -> List[Dict]:
    """
    Сортирует список операций по дате (date).

    :param operations: список словарей с данными об операциях
    :param reverse: порядок сортировки (True — убывание, False — возрастание)
    :return: новый список словарей, отсортированный по дате
    """
    return sorted(
        operations,
        key=lambda x: datetime.fromisoformat(x['date'].replace('Z', '+00:00')),
        reverse=reverse
    )
