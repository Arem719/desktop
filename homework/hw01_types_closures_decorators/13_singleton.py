"""Домашнє завдання 1, завдання 13 (додаткове). Декоратор класу — шаблон Singleton
(створюється лише один екземпляр класу)."""
import functools


def singleton(cls):
    instances = {}

    @functools.wraps(cls)
    def get_instance(*args, **kwargs):
        if cls not in instances:
            instances[cls] = cls(*args, **kwargs)
        return instances[cls]
    return get_instance


@singleton
class Config:
    def __init__(self, mode: str = "dev") -> None:
        self.mode = mode


if __name__ == "__main__":
    a = Config("prod")
    b = Config("test")   # параметри ігноруються — повертається той самий об'єкт
    print(a is b, a.mode, b.mode)  # True prod prod
