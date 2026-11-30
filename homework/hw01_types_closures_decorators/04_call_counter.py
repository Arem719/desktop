"""Домашнє завдання 1, завдання 4. Замикання, яке рахує кількість викликів декорованої функції
та повертає це значення."""
import functools


def count_calls(func):
    count = 0

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        nonlocal count
        count += 1
        print(f"[LOG] {func.__name__} викликано {count} раз(и)")
        func(*args, **kwargs)
        return count
    return wrapper


@count_calls
def greet(name: str) -> None:
    print(f"Привіт, {name}!")


if __name__ == "__main__":
    greet("Оля")
    greet("Андрій")
    calls = greet("Марія")
    print("Загальна кількість викликів:", calls)
