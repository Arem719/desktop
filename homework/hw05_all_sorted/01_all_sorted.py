"""Домашнє завдання 5, завдання 1. Список випадкових чисел; all() перевіряє, чи всі числа > 10.
Якщо так — виводимо відсортований список (sorted())."""
import random

LIMIT = 10

if __name__ == "__main__":
    numbers = [random.randint(1, 100) for _ in range(10)]
    print("Список:", numbers)
    if all(n > LIMIT for n in numbers):
        print(f"Усі числа більші за {LIMIT}. Відсортовано:", sorted(numbers))
    else:
        print(f"Не всі числа більші за {LIMIT}:",
              [n for n in numbers if n <= LIMIT], "— сортування не виконується")

    # Гарантований приклад, де умова виконується
    big = [random.randint(11, 100) for _ in range(10)]
    if all(n > LIMIT for n in big):
        print("Другий список:", big, "-> sorted:", sorted(big))
