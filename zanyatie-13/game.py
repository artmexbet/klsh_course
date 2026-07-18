# Стартовый каркас: игровой цикл. Маленький, но рабочий.
# Метки TODO(проект) — это точки роста, куда встраивать своё.

import random

from factory import CreatureFactory


class Game:
    def __init__(self):
        self.factory = CreatureFactory()
        self.team = []            # пойманные существа

    def explore(self):
        """Сходить в траву и, может быть, поймать существо."""
        species = random.choice(list(CreatureFactory.BLUEPRINTS))
        wild = self.factory.create_wild(species)
        print(f"В траве появился: {wild}")
        answer = input("Поймать? (д/н) ").strip().lower()
        if answer == "д":
            self.team.append(wild)
            print(f"{wild.name} пойман!")
            # TODO(проект): оповести журнал/достижения (Observer, занятие 8)
        else:
            print("Ты прошёл мимо.")

    def show_team(self):
        if not self.team:
            print("Команда пуста. Сходи в траву (e).")
            return
        print("Твоя команда:")
        for c in self.team:
            print(f"  {c}")

    def loop(self):
        print("=== Мини-коллекционер (стартовый каркас) ===")
        while True:
            print("\n[e] в траву   [t] команда   [q] выход")
            # TODO(проект): добавь свои пункты — [b] бой (Strategy/State), [s] магазин
            cmd = input("> ").strip().lower()
            if cmd == "e":
                self.explore()
            elif cmd == "t":
                self.show_team()
            elif cmd == "q":
                print("Пока!")
                break
            else:
                print("Не понял команду.")
