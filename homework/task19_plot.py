"""Завдання 19 (основний скрипт). Імпортує модуль з даними і будує графік
залежності Y від X за допомогою Matplotlib.
Встановлення: pip install matplotlib"""
import matplotlib.pyplot as plt

from task19_data_module import get_data

if __name__ == "__main__":
    x, y = get_data()
    plt.plot(x, y, marker="o", markersize=3, label="y = x · sin(x)")
    plt.title("Графік Y від X")
    plt.xlabel("X")
    plt.ylabel("Y")
    plt.grid(True)
    plt.legend()
    plt.savefig("task19_plot.png")
    print("Графік збережено у task19_plot.png")
    plt.show()
