"""Домашнє завдання 2, завдання 2. Знайомство з NumPy: масиви, матриці, математичні функції.
Встановлення: pip install numpy"""
import numpy as np

# 1. Створення масивів
a = np.array([1, 2, 3, 4, 5])
zeros = np.zeros((2, 3))
rng = np.arange(0, 10, 2)          # [0 2 4 6 8]
lin = np.linspace(0, 1, 5)         # 5 точок від 0 до 1
print("a =", a, "| zeros =\n", zeros, "\narange =", rng, "| linspace =", lin)

# 2. Векторні операції без циклів
print("a * 2 =", a * 2, "| a ** 2 =", a ** 2, "| a + a =", a + a)

# 3. Статистика
print("сума:", a.sum(), "середнє:", a.mean(), "мін:", a.min(), "макс:", a.max(),
      "станд. відхилення:", round(a.std(), 3))

# 4. Матриці
m = np.array([[1, 2], [3, 4]])
print("Матриця:\n", m)
print("Транспонована:\n", m.T)
print("Добуток матриць m @ m:\n", m @ m)
print("Визначник:", round(np.linalg.det(m), 2))
print("Обернена:\n", np.linalg.inv(m))

# 5. Форма масиву та reshape
b = np.arange(12).reshape(3, 4)
print("reshape(3,4):\n", b, "\nshape:", b.shape)

# 6. Індексація, зрізи і фільтрація
print("Другий рядок:", b[1], "| стовпець 0:", b[:, 0])
print("Елементи > 5:", b[b > 5])

# 7. Математичні функції
x = np.array([0, np.pi / 2, np.pi])
print("sin:", np.round(np.sin(x), 3), "| sqrt:", np.sqrt([4, 9, 16]))

# 8. Випадкові числа
gen = np.random.default_rng(42)
print("Випадкові цілі:", gen.integers(1, 100, size=5))
