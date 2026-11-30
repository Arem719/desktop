"""Домашнє завдання 3, завдання 4 (додаткове). Патерн Observer: спостерігачі підписуються на суб'єкт
і автоматично отримують оновлення при зміні його стану. Суб'єкт підтримує
протокол ітератора — по ньому можна пройти циклом for і отримати всіх
спостерігачів (кількість не обмежена)."""


class Observer:
    def __init__(self, name: str) -> None:
        self.name = name

    def update(self, state) -> None:
        print(f"  {self.name} отримав оновлення: {state}")


class Subject:
    def __init__(self) -> None:
        self._observers: list = []
        self._state = None

    def attach(self, observer: Observer) -> None:
        self._observers.append(observer)

    def detach(self, observer: Observer) -> None:
        self._observers.remove(observer)

    def __iter__(self):
        return iter(self._observers)

    @property
    def state(self):
        return self._state

    @state.setter
    def state(self, value) -> None:
        self._state = value
        self.notify()

    def notify(self) -> None:
        for observer in self:          # ітеруємось по суб'єкту
            observer.update(self._state)


if __name__ == "__main__":
    weather = Subject()
    phone, tv, site = Observer("Телефон"), Observer("Телевізор"), Observer("Сайт")
    for o in (phone, tv, site):
        weather.attach(o)

    print("Температура змінилась:")
    weather.state = "+18°C, сонячно"
    weather.detach(tv)
    print("Телевізор відписався. Нова зміна:")
    weather.state = "+12°C, дощ"
    print("Підписники:", [o.name for o in weather])
