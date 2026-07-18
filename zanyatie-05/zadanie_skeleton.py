# ЗАДАНИЕ. Убери копипасту (DRY): формулу урона — в одну функцию,
# магические числа — в именованные константы.

import random

# TODO: замени магические числа константами с понятными именами.
#       Например: LEVEL_BONUS = 2, CRIT_CHANCE = 0.2, CRIT_MULT = 2, SPECIAL_MULT = 3


def calc_damage(level, power, multiplier=1):
    # TODO: одна формула урона для всех атак:
    #   damage = (power + level * LEVEL_BONUS) * multiplier
    #   с вероятностью CRIT_CHANCE умножить на CRIT_MULT и напечатать "Критический удар!"
    #   вернуть целое число
    pass


def hero_attack(level, weapon_power):
    # TODO: верни calc_damage(level, weapon_power)
    pass


def enemy_attack(level, power):
    # TODO: верни calc_damage(level, power)
    pass


def special_attack(level, weapon_power):
    # TODO: верни calc_damage(level, weapon_power, multiplier=SPECIAL_MULT)
    pass


# --- Проверка ---
if __name__ == "__main__":
    print("Атака героя:", hero_attack(3, 10))
    print("Особый приём:", special_attack(3, 10))
