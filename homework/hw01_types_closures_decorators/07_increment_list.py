"""Домашнє завдання 1, завдання 7. Функція збільшує кожне число списку на 1 (з анотаціями типів)."""
from typing import List


def increment_all(numbers: List[int]) -> List[int]:
    return [n + 1 for n in numbers]


if __name__ == "__main__":
    print(increment_all([1, 2, 3, 10]))  # [2, 3, 4, 11]
