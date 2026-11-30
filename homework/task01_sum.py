"""Завдання 1. Анотації типів: функція, що повертає суму двох цілих чисел."""


def add(a: int, b: int) -> int:
    return a + b


if __name__ == "__main__":
    print("add(3, 4) =", add(3, 4))
