"""Домашнє завдання 1, завдання 8. Функція приймає рядок і повертає його довжину (з анотаціями типів)."""


def string_length(text: str) -> int:
    return len(text)


if __name__ == "__main__":
    print(string_length("Привіт, світ!"))  # 13
