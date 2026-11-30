"""Домашнє завдання 1, завдання 17 (додаткове). Словник {рядок: список чисел} -> новий словник,
де кожен список замінено сумою його елементів."""
from typing import Dict, List


def sum_values(data: Dict[str, List[int]]) -> Dict[str, int]:
    return {key: sum(values) for key, values in data.items()}


if __name__ == "__main__":
    grades = {"Оля": [10, 12, 11], "Петро": [7, 8], "Ірина": []}
    print(sum_values(grades))  # {'Оля': 33, 'Петро': 15, 'Ірина': 0}
