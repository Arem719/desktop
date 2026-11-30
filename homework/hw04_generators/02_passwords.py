"""Домашнє завдання 4, завдання 2. Генератор усіх можливих паролів з малих латинських літер і цифр
до заданої довжини. Використовуємо його для паролів довжиною 4."""
import itertools
import string
from typing import Iterator

ALPHABET = string.ascii_lowercase + string.digits   # 36 символів


def passwords(max_length: int) -> Iterator[str]:
    for length in range(1, max_length + 1):
        for combo in itertools.product(ALPHABET, repeat=length):
            yield "".join(combo)


def passwords_of_length(length: int) -> Iterator[str]:
    for combo in itertools.product(ALPHABET, repeat=length):
        yield "".join(combo)


if __name__ == "__main__":
    gen4 = passwords_of_length(4)
    print("Перші 10 паролів довжиною 4:", [next(gen4) for _ in range(10)])
    total4 = sum(1 for _ in passwords_of_length(4))
    print("Усього паролів довжиною 4:", total4)              # 36**4 = 1 679 616
    print("Усього паролів довжиною 1..4:", sum(1 for _ in passwords(4)))
