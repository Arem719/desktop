"""Домашнє завдання 1, завдання 2. Замикання, що створює і повертає генератор послідовності.
Початкове значення і крок — параметри зовнішньої функції."""
from typing import Iterator


def make_sequence(start: int, step: int) -> Iterator[int]:
    def generate() -> Iterator[int]:
        # start і step беруться із зовнішньої функції — це і є замикання
        value = start
        while True:
            yield value
            value += step

    return generate()


if __name__ == "__main__":
    seq = make_sequence(10, 5)
    print([next(seq) for _ in range(5)])  # [10, 15, 20, 25, 30]
