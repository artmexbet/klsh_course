# Мини-демо в консоли: заводим существо и ухаживаем за ним.
#
# Запусти этот файл (Shift+F10 в PyCharm) и понажимай команды.
# Код использует класс Creature из соседнего файла creature.py.

from creature import Creature


def main():
    print("=== Твоё первое существо ===")
    name = input("Как назовём существо? ").strip() or "Безымянный"
    pet = Creature(name, "Огнелис")

    print(f"\nПоздравляем! Теперь у тебя есть {pet.species} по имени {pet.name}.")

    while True:
        print()
        pet.status()
        print("\nЧто делаем?")
        print("  [f] покормить   [p] поиграть   [r] отдохнуть   [q] выйти")
        command = input("> ").strip().lower()

        if command == "f":
            pet.feed()
        elif command == "p":
            pet.play()
        elif command == "r":
            pet.rest()
        elif command == "q":
            print(f"Пока! {pet.name} будет скучать.")
            break
        else:
            print("Не понял команду. Нажми f, p, r или q.")


if __name__ == "__main__":
    main()
