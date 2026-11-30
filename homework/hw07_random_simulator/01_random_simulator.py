"""Домашнє завдання 7, завдання 1. Симулятор випадкових подій на модулі random:
кидок кубиків, вибір переможця, генерація числових послідовностей."""
import random


def ask_int(prompt: str, default: int) -> int:
    raw = input(f"{prompt} [{default}]: ").strip()
    try:
        return int(raw) if raw else default
    except ValueError:
        print("Не число — беру", default)
        return default


def roll_dice() -> None:
    count = ask_int("Скільки кубиків", 2)
    sides = ask_int("Скільки граней", 6)
    rolls = [random.randint(1, sides) for _ in range(count)]
    print("Випало:", rolls, "| сума:", sum(rolls))


def pick_winner() -> None:
    names = [n.strip() for n in input("Учасники через кому: ").split(",") if n.strip()]
    if not names:
        print("Список порожній.")
        return
    winners = ask_int("Скільки переможців", 1)
    winners = min(winners, len(names))
    print("Переможці:", ", ".join(random.sample(names, winners)))


def number_sequence() -> None:
    length = ask_int("Довжина послідовності", 10)
    low = ask_int("Мінімум", 1)
    high = ask_int("Максимум", 100)
    seed_raw = input("Seed (Enter — випадковий): ").strip()
    gen = random.Random(int(seed_raw)) if seed_raw.lstrip("-").isdigit() else random.Random()
    seq = [gen.randint(low, high) for _ in range(length)]
    print("Послідовність:", seq)
    print("Перемішана:", random.sample(seq, len(seq)))
    print("Випадковий дробовий:", round(gen.uniform(low, high), 3))


def main() -> None:
    menu = {"1": roll_dice, "2": pick_winner, "3": number_sequence}
    while True:
        print("\n1 — кинути кубики  2 — вибрати переможця  3 — числова послідовність  0 — вихід")
        choice = input("> ").strip()
        if choice == "0":
            break
        menu.get(choice, lambda: print("Невідома команда."))()


if __name__ == "__main__":
    main()
