"""Домашнє завдання 4, завдання 5 (додаткове). Емуляція CSV як списку списків: генератор повертає
кожен рядок як словник {заголовок: значення}."""
from typing import Dict, Iterator, List


def csv_rows(data: List[List[str]]) -> Iterator[Dict[str, str]]:
    headers = data[0]
    for row in data[1:]:
        yield dict(zip(headers, row))


if __name__ == "__main__":
    csv_data = [
        ["name", "age", "city"],
        ["Оля", "21", "Київ"],
        ["Петро", "34", "Львів"],
        ["Ірина", "28", "Одеса"],
    ]
    for record in csv_rows(csv_data):
        print(record)
