"""Домашнє завдання 1, завдання 12 (додаткове). Замикання для простого керування доступом:
функція приймає пароль і повертає іншу функцію, яка виконується лише
з правильним паролем."""
from typing import Callable


def protect(password: str, action: Callable[[], str]) -> Callable[[str], str]:
    def guarded(entered: str) -> str:
        if entered != password:
            return "Доступ заборонено: неправильний пароль"
        return action()
    return guarded


def secret_data() -> str:
    return "Секретні дані: 42"


if __name__ == "__main__":
    open_safe = protect("qwerty", secret_data)
    print(open_safe("12345"))
    print(open_safe("qwerty"))
