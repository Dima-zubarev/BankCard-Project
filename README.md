# Проект: Виджет банковских операций

## Цель проекта
Разработка виджета для отображения банковских операций клиента с фильтрацией и сортировкой.

## Описание проекта
Проект для работы с банковскими картами и счетами: маскировка номеров, обработка операций, форматирование дат.

## Установка
1. Клонируйте репозиторий: `git clone https://github.com/Dima-zubarev/BankCard-Project.git`
2. Перейдите в директорию проекта: `cd BankCard-Project`
3. Установите зависимости (если есть): `pip install -r requirements.txt`

## Использование
Модуль `src.processing` содержит две функции:
- `filter_by_state(operations, state='EXECUTED')`: фильтрует операции по состоянию.
- `sort_by_date(operations, reverse=True)`: сортирует операции по дате.

## Примеры работы
```python
from src.processing import filter_by_state, sort_by_date

operations = [
    {'id': 41428829, 'state': 'EXECUTED', 'date': '2019-07-03T18:35:29.512364'},
    {'id': 939719570, 'state': 'EXECUTED', 'date': '2018-06-30T02:08:58.425572'},
    {'id': 594226727, 'state': 'CANCELED', 'date': '2018-09-12T21:27:25.241689'},
    {'id': 615064591, 'state': 'CANCELED', 'date': '2018-10-14T08:21:33.419441'}
]

filtered = filter_by_state(operations, 'CANCELED')
sorted_ops = sort_by_date(operations, False)
# BankCard-Project