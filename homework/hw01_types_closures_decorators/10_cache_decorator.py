"""Домашнє завдання 1, завдання 10 (додаткове). Декоратор, що кешує результати викликів функції."""
import functools


def cache(func):
    storage = {}

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        key = (args, tuple(sorted(kwargs.items())))
        if key in storage:
            print(f"[кеш] {func.__name__}{args} -> беру збережений результат")
            return storage[key]
        result = func(*args, **kwargs)
        storage[key] = result
        return result
    return wrapper


@cache
def slow_square(n: int) -> int:
    print(f"Обчислюю {n}^2 ...")
    return n * n


if __name__ == "__main__":
    print(slow_square(4))
    print(slow_square(4))   # з кешу, без обчислення
    print(slow_square(5))
