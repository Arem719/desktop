"""Домашнє завдання 1, завдання 5. Декоратор, що вимірює і виводить час виконання будь-якої функції."""
import functools
import time


def timer(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"{func.__name__} виконувалась {elapsed:.6f} с")
        return result
    return wrapper


@timer
def slow_sum(n: int) -> int:
    return sum(i * i for i in range(n))


@timer
def sleepy() -> None:
    time.sleep(0.3)


if __name__ == "__main__":
    print("Результат:", slow_sum(1_000_000))
    sleepy()
