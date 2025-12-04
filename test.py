from src.widget import mask_account_card, get_date

# Тест карт
print(mask_account_card("Visa Platinum 7000792289606361"))  # Visa Platinum 7000 79** **** 6361
print(mask_account_card("Maestro 1596837868705199"))        # Maestro 1596 83** **** 5199
print(mask_account_card("MasterCard 7158300734726758"))     # MasterCard 7158 30** **** 6758
print(mask_account_card("Visa Classic 6831982476737658"))   # Visa Classic 6831 98** **** 7658

# Тест счетов
print(mask_account_card("Счет 73654108430135874305"))       # Счет **4305
print(mask_account_card("Счет 64686473678894779589"))       # Счет **9589

# Тест даты
print(get_date("2024-03-11T02:26:18.671407"))               # 11.03.2024
