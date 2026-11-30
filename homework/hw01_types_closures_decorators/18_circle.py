"""Домашнє завдання 1, завдання 18 (додаткове). Клас геометричної фігури (круг) з методами для
площі та периметра. Анотації типів у конструкторі й методах."""
import math


class Circle:
    def __init__(self, radius: float) -> None:
        if radius < 0:
            raise ValueError("Радіус не може бути від'ємним")
        self.radius: float = radius

    def area(self) -> float:
        return math.pi * self.radius ** 2

    def perimeter(self) -> float:
        return 2 * math.pi * self.radius

    def __repr__(self) -> str:
        return f"Circle(radius={self.radius})"


if __name__ == "__main__":
    c = Circle(5)
    print(c)
    print(f"Площа: {c.area():.2f}")
    print(f"Периметр: {c.perimeter():.2f}")
