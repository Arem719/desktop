"""Домашнє завдання 1, завдання 15 (додаткове). Декоратор обмежує виклик функції за рівнем доступу.
Параметр декоратора — потрібний рівень доступу."""
import functools

LEVELS = {"guest": 0, "user": 1, "admin": 2}


def require_access(level: str):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(user_level: str, *args, **kwargs):
            if LEVELS.get(user_level, -1) < LEVELS[level]:
                print(f"Відмовлено: '{func.__name__}' потребує рівня '{level}', "
                      f"а у вас '{user_level}'")
                return None
            return func(user_level, *args, **kwargs)
        return wrapper
    return decorator


@require_access("admin")
def delete_user(user_level: str, username: str) -> str:
    return f"Користувача {username} видалено"


@require_access("user")
def read_profile(user_level: str) -> str:
    return "Ваш профіль: ..."


if __name__ == "__main__":
    print(delete_user("user", "ivan"))
    print(delete_user("admin", "ivan"))
    print(read_profile("guest"))
    print(read_profile("user"))
