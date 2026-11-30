"""Домашнє завдання 3, завдання 1. Серія ітераторів, де кожен використовує результати попереднього:
цілі числа -> лише парні -> квадрати. Виводимо перші 10 результатів."""


class Integers:
    """Нескінченна послідовність цілих чисел, починаючи з start."""
    def __init__(self, start: int = 1) -> None:
        self.current = start

    def __iter__(self):
        return self

    def __next__(self) -> int:
        value = self.current
        self.current += 1
        return value


class EvenFilter:
    """Пропускає лише парні числа з іншого ітератора."""
    def __init__(self, source) -> None:
        self.source = iter(source)

    def __iter__(self):
        return self

    def __next__(self) -> int:
        while True:
            value = next(self.source)
            if value % 2 == 0:
                return value


class Squarer:
    """Підносить кожне число з іншого ітератора до квадрата."""
    def __init__(self, source) -> None:
        self.source = iter(source)

    def __iter__(self):
        return self

    def __next__(self) -> int:
        return next(self.source) ** 2


if __name__ == "__main__":
    pipeline = Squarer(EvenFilter(Integers(1)))
    for _ in range(10):
        print(next(pipeline), end=" ")   # 4 16 36 64 100 144 196 256 324 400
    print()
