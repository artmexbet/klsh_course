# Единая боевая математика. Формула урона написана ОДИН раз.

import random

from balance import LEVEL_BONUS, CRIT_CHANCE, CRIT_MULT, SPECIAL_MULT


def calc_damage(level, power, multiplier=1):
    """Единая формула урона для ЛЮБОЙ атаки."""
    damage = (power + level * LEVEL_BONUS) * multiplier
    if random.random() < CRIT_CHANCE:
        damage = damage * CRIT_MULT
        print("  Критический удар!")
    return int(damage)


def hero_attack(level, weapon_power):
    return calc_damage(level, weapon_power)


def enemy_attack(level, power):
    return calc_damage(level, power)


def special_attack(level, weapon_power):
    return calc_damage(level, weapon_power, multiplier=SPECIAL_MULT)


if __name__ == "__main__":
    print("Обычная атака:", hero_attack(3, 10))
    print("Особый приём:", special_attack(3, 10))
