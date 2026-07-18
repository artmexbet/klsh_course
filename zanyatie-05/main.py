# Демо: вся математика игры собрана из одной формулы и одного файла настроек.
# Открой balance.py, поменяй одно число — и увидишь, как меняется вся игра.

import balance
from battle_math import hero_attack, special_attack
from prices import final_price


def main():
    print("=== Боевая математика (DRY) ===")
    print("Атака героя:      ", hero_attack(3, 10))
    print("Особый приём:     ", special_attack(3, 10))
    print("Цена товара (100):", final_price(100))
    print()
    print(f"Все настройки — в balance.py. Сейчас CRIT_CHANCE = {balance.CRIT_CHANCE}.")
    print("Поменяй там одно число — изменится вся игра, а не одно место.")


if __name__ == "__main__":
    main()
