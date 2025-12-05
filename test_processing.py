from src.processing import filter_by_state, sort_by_date

operations = [
    {'id': 41428829, 'state': 'EXECUTED', 'date': '2019-07-03T18:35:29.512364'},
    {'id': 939719570, 'state': 'EXECUTED', 'date': '2018-06-30T02:08:58.425572'},
    {'id': 594226727, 'state': 'CANCELED', 'date': '2018-09-12T21:27:25.241689'},
    {'id': 615064591, 'state': 'CANCELED', 'date': '2018-10-14T08:21:33.419441'}
]

# Тест filter_by_state
print("Фильтрация по EXECUTED:")
print(filter_by_state(operations))
print("Фильтрация по CANCELED:")
print(filter_by_state(operations, 'CANCELED'))

# Тест sort_by_date
print("Сортировка по убыванию:")
print(sort_by_date(operations))
print("Сортировка по возрастанию:")
print(sort_by_date(operations, False))
