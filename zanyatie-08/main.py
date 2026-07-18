# Демо: события и реакции развязаны.
# Главная фишка — выключить звук можно простой отпиской, не трогая код ловли.

from observer import GameEvents, Journal, AchievementTracker, SoundPlayer


def main():
    events = GameEvents()
    journal = Journal()
    achievements = AchievementTracker()
    sound = SoundPlayer()

    events.subscribe(journal)
    events.subscribe(achievements)
    events.subscribe(sound)

    print("=== Ловим существ ===")
    for name in ["Огнелис", "Водоплюх", "Листожук"]:
        print(f"Ты поймал: {name}!")
        events.notify("creature_caught", name)
        print()

    print("=== Выключаем звук (отписываем SoundPlayer) ===")
    events.unsubscribe(sound)
    print("Ты поймал: Крылокрыс!")
    events.notify("creature_caught", "Крылокрыс")

    print("\n=== Повышение уровня ===")
    events.notify("level_up", 2)

    print("\nДневник:", journal.entries)


if __name__ == "__main__":
    main()
