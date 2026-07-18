# ЗАДАНИЕ. Свяжи события и реакции через Observer.


class Observer:
    def update(self, event, data):
        pass


class GameEvents:
    """Subject: хранит подписчиков и рассылает им события."""
    def __init__(self):
        # TODO: заведи пустой список self._observers
        pass

    def subscribe(self, observer):
        # TODO: добавь наблюдателя в список
        pass

    def notify(self, event, data):
        # TODO: пройди по всем наблюдателям и вызови observer.update(event, data)
        pass


class Journal(Observer):
    def __init__(self):
        self.entries = []

    def update(self, event, data):
        # TODO: если event == "creature_caught" — запиши в entries и напечатай
        pass


# TODO: сделай AchievementTracker(Observer): считает пойманных,
#       на 3-м печатает достижение "Начинающий коллекционер"


# --- Проверка ---
if __name__ == "__main__":
    events = GameEvents()
    events.subscribe(Journal())
    # events.subscribe(AchievementTracker())
    for name in ["Огнелис", "Водоплюх", "Листожук"]:
        print(f"Ты поймал: {name}!")
        events.notify("creature_caught", name)
