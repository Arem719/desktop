"""Домашнє завдання 6, завдання 1. Файловий менеджер на модулях os та sys.
Директорію можна передати аргументом (python task32_file_manager.py шлях)
або ввести з клавіатури. Показує файли, розмір, дату зміни; дозволяє
перейменувати, видалити файл або створити теку."""
import os
import sys
import time


def human_size(size: int) -> str:
    for unit in ("Б", "КБ", "МБ", "ГБ"):
        if size < 1024:
            return f"{size:.0f} {unit}" if unit == "Б" else f"{size:.1f} {unit}"
        size /= 1024
    return f"{size:.1f} ТБ"


def list_dir(path: str) -> None:
    entries = sorted(os.listdir(path))
    if not entries:
        print("  (порожньо)")
    print(f"  {'Назва':<35}{'Розмір':>12}  Змінено")
    for name in entries:
        full = os.path.join(path, name)
        mtime = time.strftime("%Y-%m-%d %H:%M", time.localtime(os.path.getmtime(full)))
        if os.path.isdir(full):
            print(f"  {name + '/':<35}{'<тека>':>12}  {mtime}")
        else:
            print(f"  {name:<35}{human_size(os.path.getsize(full)):>12}  {mtime}")


def rename(path: str) -> None:
    old = input("Поточна назва: ").strip()
    new = input("Нова назва: ").strip()
    src, dst = os.path.join(path, old), os.path.join(path, new)
    if not os.path.exists(src):
        print("Такого файлу немає.")
    elif os.path.exists(dst):
        print("Файл з новою назвою вже існує.")
    else:
        os.rename(src, dst)
        print("Перейменовано.")


def delete(path: str) -> None:
    name = input("Файл для видалення: ").strip()
    full = os.path.join(path, name)
    if not os.path.isfile(full):
        print("Такого файлу немає (теки не видаляються).")
        return
    if input(f"Точно видалити '{name}'? (так/ні): ").strip().lower() in ("так", "y", "yes", "т"):
        os.remove(full)
        print("Видалено.")
    else:
        print("Скасовано.")


def make_dir(path: str) -> None:
    name = input("Назва нової теки: ").strip()
    full = os.path.join(path, name)
    if os.path.exists(full):
        print("Вже існує.")
    else:
        os.makedirs(full)
        print("Теку створено.")


def main() -> None:
    path = sys.argv[1] if len(sys.argv) > 1 else input("Введіть шлях до директорії: ").strip()
    if not os.path.isdir(path):
        print(f"Помилка: '{path}' не є директорією.")
        sys.exit(1)
    path = os.path.abspath(path)
    actions = {"1": list_dir, "2": rename, "3": delete, "4": make_dir}
    while True:
        print(f"\nДиректорія: {path}")
        print("1 — список файлів  2 — перейменувати  3 — видалити  4 — нова тека  0 — вихід")
        choice = input("> ").strip()
        if choice == "0":
            print("До побачення!")
            sys.exit(0)
        action = actions.get(choice)
        if action:
            try:
                action(path)
            except OSError as e:
                print("Помилка ОС:", e)
        else:
            print("Невідома команда.")


if __name__ == "__main__":
    main()
