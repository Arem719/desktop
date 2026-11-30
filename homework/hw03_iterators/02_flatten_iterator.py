"""Домашнє завдання 3, завдання 2. Клас-ітератор по багаторівневому списку: повертає всі значення,
ніби це один плоский список."""


class FlattenIterator:
    def __init__(self, nested: list) -> None:
        self.stack = [iter(nested)]   # стек ітераторів для кожного рівня

    def __iter__(self):
        return self

    def __next__(self):
        while self.stack:
            try:
                item = next(self.stack[-1])
            except StopIteration:
                self.stack.pop()
                continue
            if isinstance(item, list):
                self.stack.append(iter(item))
            else:
                return item
        raise StopIteration


if __name__ == "__main__":
    data = [1, [2, 3, [4, 5]], 6, [[7], [], [8, [9, [10]]]]]
    print(list(FlattenIterator(data)))   # [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    for x in FlattenIterator([[["a"]], "b", ["c", ["d"]]]):
        print(x, end=" ")
    print()
