"""Завдання 19 (модуль). Містить функцію, яка повертає набір даних X та Y.
Імпортується в task19_plot.py."""
from typing import List, Tuple
import math


def get_data(n: int = 50) -> Tuple[List[float], List[float]]:
    x = [i * 0.2 for i in range(n)]
    y = [math.sin(v) * v for v in x]
    return x, y
