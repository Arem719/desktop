"""Домашнє завдання 1, завдання 3. Декоратор, що логує аргументи виклику функції та її результат."""
import functools


def log_calls(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"[LOG] Виклик {func.__name__} з args={args}, kwargs={kwargs}")
        result = func(*args, **kwargs)
        print(f"[LOG] {func.__name__} повернула {result!r}")
        return result
    return wrapper


@log_calls
def multiply(a: int, b: int) -> int:
    return a * b


if __name__ == "__main__":
    multiply(6, 7)
    multiply(2, b=9)
