"""Модуль для маскировки номеров банковских карт и счетов."""


def get_mask_card_number(card_number: int) -> str:
    """
    Маскирует номер банковской карты по правилу XXXX XX** **** XXXX.

    Args:
        card_number (int): Номер карты в виде целого числа.

    Returns:
        str: Маска номера карты с видимыми первыми 6 и последними 4 цифрами.

    Example:
        >>> get_mask_card_number(7000792289606361)
        '7000 79** **** 6361'
    """
    card_str = str(card_number)
    if len(card_str) != 16:
        raise ValueError("Номер карты должен содержать 16 цифр")

    return "{0} {1}** **** {2}".format(card_str[:4], card_str[4:6], card_str[-4:])


def get_mask_account(account_number: int) -> str:
    """
    Маскирует номер банковского счета по правилу **XXXX.

    Args:
        account_number (int): Номер счета в виде целого числа.

    Returns:
        str: Маска номера счета с видимыми последними 4 цифрами.

    Example:
        >>> get_mask_account(73654108430135874305)
        '**4305'
    """
    account_str = str(account_number)
    if len(account_str) < 4:
        raise ValueError("Номер счета должен содержать минимум 4 цифры")

    return "**{0}".format(account_str[-4:])
