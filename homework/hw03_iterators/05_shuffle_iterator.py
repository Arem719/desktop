"""Домашнє завдання 3, завдання 5 (додаткове). Ітератор, що "тасує" список перед ітерацією:
кожен елемент повертається рівно один раз у випадковому порядку,
потім StopIteration. Працює з циклом for."""
import random


class ShuffleIterator:
    def __init__(self, items: list) -> None:
        self._items = list(items)       # копія — оригінал не змінюється
        random.shuffle(self._items)
        self._index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self._index >= len(self._items):
            raise StopIteration
        item = self._items[self._index]
        self._index += 1
        return item


if __name__ == "__main__":
    fruits = ["яблуко", "банан", "вишня", "груша", "слива"]
    for fruit in ShuffleIterator(fruits):
        print(fruit)
    result = list(ShuffleIterator(range(10)))
    print(result, "| кожен рівно раз:", sorted(result) == list(range(10)))
