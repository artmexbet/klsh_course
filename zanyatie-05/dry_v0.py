# ЗАРИСОВКА v0 — копипаста и магические числа.
#
# Формула урона переписана в ТРЁХ функциях. Скидка в магазине — в двух.
# Числа 2, 0.2, 3, 15 нигде не подписаны — что они значат?

import random


def hero_attack(level, weapon_power):
    damage = weapon_power + level * 2
    if random.random() < 0.2:
        damage = damage * 2
        print("  Критический удар!")
    return damage


def enemy_attack(level, power):
    damage = power + level * 2            # та же формула, скопирована
    if random.random() < 0.2:
        damage = damage * 2
        print("  Критический удар!")
    return damage


def special_attack(level, weapon_power):
    damage = weapon_power + level * 2     # снова та же формула...
    damage = damage * 3                   # ...только с множителем 3
    if random.random() < 0.2:
        damage = damage * 2
        print("  Критический удар!")
    return damage


# И в магазине то же самое — скидка 15% посчитана в двух местах:
def price_in_shop(base):
    return base - base * 15 // 100


def price_at_checkout(base):
    return base - base * 15 // 100        # та же скидка, скопирована


if __name__ == "__main__":
    print("Атака героя:", hero_attack(3, 10))
    print("Особый приём:", special_attack(3, 10))
    print("Цена в магазине:", price_in_shop(100))


# ВОПРОСЫ ДЛЯ РАЗБОРА:
# 1. Сколько раз повторяется блок "if random.random() < 0.2: damage *= 2"?
# 2. Хотим сделать крит-шанс 25%. В скольких местах правим?
# 3. Что значит число 2 в "level * 2"? А 3 в special_attack? Дай им имена.
