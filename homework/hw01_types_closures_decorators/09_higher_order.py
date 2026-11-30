"""Домашнє завдання 1, завдання 9 (додаткове). Функція вищого порядку: приймає функцію і повертає
нову функцію. Анотації типів для зовнішньої та вкладеної функцій."""
from typing import Callable


def apply_twice(func: Callable[[int], int]) -> Callable[[int], int]:
    def inner(x: int) -> int:
        return func(func(x))
    return inner


def add_three(x: int) -> int:
    return x + 3


if __name__ == "__main__":
    add_six = apply_twice(add_three)
    print(add_six(10))                         # 16
    print(apply_twice(lambda x: x * x)(3))     # 81
