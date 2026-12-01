"""Домашнє завдання 1, завдання 6. Декоратор, що перевіряє, чи відповідають аргументи функції
визначеним типам (анотаціям). Якщо ні — виводить повідомлення."""
import functools
import inspect


def check_types(func):
    sig = inspect.signature(func)

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        bound = sig.bind(*args, **kwargs)
        for name, value in bound.arguments.items():
            expected = func.__annotations__.get(name)
            if isinstance(expected, type) and not isinstance(value, expected):
                print(f"Помилка: аргумент '{name}' має бути {expected.__name__}, "
                      f"а отримано {type(value).__name__} ({value!r})")
                return None
        return func(*args, **kwargs)
    return wrapper


@check_types
def repeat(text: str, times: int) -> str:
    return text * times


if __name__ == "__main__":
    print(repeat("ab", 3))      # ababab
    print(repeat("ab", "3"))    # повідомлення про помилку, None
    print(repeat(5, 2))         # повідомлення про помилку, None
