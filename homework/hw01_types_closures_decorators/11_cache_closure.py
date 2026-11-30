"""Домашнє завдання 1, завдання 11 (додаткове). Функція-замикання, яка обгортає будь-яку функцію
для кешування її результатів (без синтаксису @, явно через замикання)."""
from typing import Any, Callable, Dict, Tuple


def memoize(func: Callable[..., Any]) -> Callable[..., Any]:
    memo: Dict[Tuple, Any] = {}

    def cached(*args: Any) -> Any:
        if args not in memo:
            memo[args] = func(*args)
        return memo[args]

    return cached


def fib(n: int) -> int:
    return n if n < 2 else fib(n - 1) + fib(n - 2)


if __name__ == "__main__":
    fib = memoize(fib)            # тепер і рекурсивні виклики йдуть через кеш
    print("fib(80) =", fib(80))   # миттєво завдяки кешу
