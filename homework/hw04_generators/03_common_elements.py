"""Домашнє завдання 4, завдання 3 (додаткове). Генератор елементів, що є в обох списках.
Кожен елемент повертається лише один раз."""
from typing import Iterator, List


def common_elements(a: List, b: List) -> Iterator:
    in_b = set(b)
    seen = set()
    for item in a:
        if item in in_b and item not in seen:
            seen.add(item)
            yield item


if __name__ == "__main__":
    x = [1, 2, 2, 3, 4, 4, 5, 9]
    y = [4, 4, 2, 7, 9, 9, 0]
    print(list(common_elements(x, y)))   # [2, 4, 9]
