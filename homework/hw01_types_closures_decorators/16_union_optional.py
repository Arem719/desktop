"""Домашнє завдання 1, завдання 16 (додаткове). Функція приймає int, str або None.
int -> подвоєне значення, str -> довжина рядка, None -> None.
Використано Union і Optional."""
from typing import Optional, Union


def process(value: Optional[Union[int, str]]) -> Optional[int]:
    if value is None:
        return None
    if isinstance(value, int):
        return value * 2
    return len(value)


if __name__ == "__main__":
    print(process(21))        # 42
    print(process("Python"))  # 6
    print(process(None))      # None
