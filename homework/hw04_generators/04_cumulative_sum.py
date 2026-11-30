"""Домашнє завдання 4, завдання 4 (додаткове). Генератор кумулятивної суми елементів списку."""
from typing import Iterator, List


def cumulative_sum(numbers: List[float]) -> Iterator[float]:
    total = 0
    for n in numbers:
        total += n
        yield total


if __name__ == "__main__":
    gen = cumulative_sum([1, 2, 3, 4, 5])
    print(next(gen))   # 1
    print(next(gen))   # 3
    print(next(gen))   # 6
    print(list(gen))   # [10, 15] — решта
