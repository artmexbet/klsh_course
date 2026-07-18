# Демо: теперь Покедекс действительно один на всю игру.
# Сравни с singleton_v0.py — там записи из разных мест терялись.

from singleton import Pokedex


def explore_forest():
    Pokedex().register("Огнелис")


def explore_cave():
    Pokedex().register("Камнеглав")


def main():
    explore_forest()
    explore_cave()
    print("\nИтоговый Покедекс:", Pokedex().seen)   # оба вида — один экземпляр

    # Ловушка на подумать: этот код нигде не получал Pokedex как параметр —
    # он берёт его "из воздуха". Это удобно, но делает зависимость скрытой.


if __name__ == "__main__":
    main()
