"""Домашнє завдання 1, завдання 14 (додаткове). Декоратор, що повторює виклик функції, якщо виникає
певний виняток. Кількість повторів і тип винятку — параметри декоратора."""
import functools
import random


def retry(times: int, exception: type = Exception):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except exception as e:
                    print(f"Спроба {attempt}/{times} невдала: {e}")
                    if attempt == times:
                        raise
        return wrapper
    return decorator


@retry(times=5, exception=ConnectionError)
def unstable_request() -> str:
    if random.random() < 0.7:
        raise ConnectionError("сервер не відповідає")
    return "Дані отримано!"


if __name__ == "__main__":
    try:
        print(unstable_request())
    except ConnectionError:
        print("Усі спроби вичерпано.")
