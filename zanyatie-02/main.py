# Демо: два защищённых объекта работают вместе.
# Кошелёк стережёт золото, существо стережёт свои характеристики.
# Запусти файл (Shift+F10) и попробуй уйти в минус — не выйдет.

from creature import Creature
from wallet import Wallet


def main():
    print("=== Уход за существом (с кошельком) ===")
    pet = Creature("Огонёк", "Огнелис")
    wallet = Wallet(50)

    while True:
        print()
        pet.status()
        print(f"  золото:     {wallet.gold}")
        print("\n[p] поиграть  [r] отдохнуть  [b] купить лакомство (10) и покормить  [q] выход")
        cmd = input("> ").strip().lower()

        if cmd == "p":
            pet.play()
        elif cmd == "r":
            pet.rest()
        elif cmd == "b":
            if wallet.spend(10):
                pet.feed()
                print("Лакомство куплено, существо покормлено!")
        elif cmd == "q":
            print("Пока!")
            break
        else:
            print("Не понял команду.")


if __name__ == "__main__":
    main()
