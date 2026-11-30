"""Домашнє завдання 3, завдання 3 (додаткове). Генератор нескінченної арифметичної прогресії
з початкового числа і різниці; додатковий параметр обмежує кількість елементів."""
from typing import Iterator, Optional


def arithmetic_progression(start: float, diff: float,
                           limit: Optional[int] = None) -> Iterator[float]:
    count = 0
    value = start
    while limit is None or count < limit:
        yield value
        value += diff
        count += 1


if __name__ == "__main__":
    print(list(arithmetic_progression(1, 3, limit=8)))   # 1 4 7 ... 22
    infinite = arithmetic_progression(100, -10)          # без обмеження
    print([next(infinite) for _ in range(5)])            # [100, 90, 80, 70, 60]
