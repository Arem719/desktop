"""Модуль до завдання 1. Містить функцію, яка повертає набір даних X та Y.
Імпортується в 01_plot.py."""
from typing import List, Tuple
import math


def get_data(n: int = 50) -> Tuple[List[float], List[float]]:
    x = [i * 0.2 for i in range(n)]
    y = [math.sin(v) * v for v in x]
    return x, y
