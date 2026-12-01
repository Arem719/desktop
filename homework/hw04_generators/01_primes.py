"""Домашнє завдання 4, завдання 1. Нескінченний генератор простих чисел (перебір дільників)."""
from typing import Iterator


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def primes() -> Iterator[int]:
    n = 2
    while True:
        if is_prime(n):
            yield n
        n += 1


if __name__ == "__main__":
    gen = primes()
    print([next(gen) for _ in range(20)])
