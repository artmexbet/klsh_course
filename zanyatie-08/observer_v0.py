# ЗАРИСОВКА v0 — реакции на событие зашиты жёстко.
#
# Функция ловли САМА дёргает журнал, достижения и звук.
# Хочешь новую реакцию — правь catch_creature. Она обязана знать про всех.

journal = []
caught_count = 0


def check_achievements():
    global caught_count
    caught_count += 1
    if caught_count == 3:
        print("  [Достижение] 'Начинающий коллекционер' — поймано 3 существа!")


def play_sound():
    print("  [Звук] дзынь!")


def catch_creature(name):
    print(f"Ты поймал: {name}!")
    # жёстко зашитые реакции — ловля знает про журнал, достижения и звук:
    journal.append(name)
    print(f"  [Журнал] записал: {name}")
    check_achievements()
    play_sound()


if __name__ == "__main__":
    for n in ["Огнелис", "Водоплюх", "Листожук"]:
        catch_creature(n)
        print()


# ВОПРОСЫ ДЛЯ РАЗБОРА:
# 1. Добавить реакцию "показать салют" — какую функцию правишь?
# 2. catch_creature знает про журнал, достижения и звук. Не слишком ли много обязанностей?
# 3. Как временно выключить звук, не трогая catch_creature?
