# РЕШЕНИЕ — паттерн Observer.
# Источник события (GameEvents) рассылает событие, не зная, кто и как отреагирует.


class Observer:
    """Тот, кто хочет узнавать о событиях игры."""
    def update(self, event, data):
        pass


class GameEvents:
    """Subject: хранит подписчиков и рассылает им события."""
    def __init__(self):
        self._observers = []

    def subscribe(self, observer):
        self._observers.append(observer)

    def unsubscribe(self, observer):
        self._observers.remove(observer)

    def notify(self, event, data):
        for observer in self._observers:
            observer.update(event, data)


class Journal(Observer):
    """Ведёт дневник событий."""
    def __init__(self):
        self.entries = []

    def update(self, event, data):
        if event == "creature_caught":
            self.entries.append(f"Пойман: {data}")
            print(f"  [Журнал] записал: пойман {data}")
        elif event == "level_up":
            self.entries.append(f"Новый уровень: {data}")
            print(f"  [Журнал] записал: уровень {data}")


class AchievementTracker(Observer):
    """Выдаёт достижения за поимку существ."""
    def __init__(self):
        self.caught_count = 0

    def update(self, event, data):
        if event == "creature_caught":
            self.caught_count += 1
            if self.caught_count == 3:
                print("  [Достижение] 'Начинающий коллекционер' — поймано 3 существа!")


class SoundPlayer(Observer):
    """Проигрывает звук (в консоли — просто печатает)."""
    def update(self, event, data):
        print("  [Звук] дзынь!")


if __name__ == "__main__":
    events = GameEvents()
    events.subscribe(Journal())
    events.subscribe(AchievementTracker())
    events.subscribe(SoundPlayer())

    # игра просто "объявляет" событие, не зная, кто на него отреагирует
    for name in ["Огнелис", "Водоплюх", "Листожук"]:
        print(f"Ты поймал: {name}!")
        events.notify("creature_caught", name)
        print()
