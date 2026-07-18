# Демо: парад существ и простая дуэль.
# Обрати внимание: и parade(), и duel() работают с любыми видами существ,
# не спрашивая, кто именно перед ними. Это и есть полиморфизм.

import random

from creature import FireLizard, WaterCreature, GrassBug


def parade():
    print("=== Парад существ ===")
    team = [FireLizard("Искр"), WaterCreature("Капля"), GrassBug("Шуршик")]
    for c in team:
        c.sound()


def duel(a, b):
    print(f"\n=== Дуэль: {a.name} против {b.name} ===")
    fighters = [a, b]
    turn = 0
    while a.is_alive() and b.is_alive():
        attacker = fighters[turn % 2]
        defender = fighters[(turn + 1) % 2]
        attacker.special()
        dmg = random.randint(6, 12)
        defender.take_damage(dmg)
        print(f"  {defender.name} получает {dmg} урона (hp={defender.hp})")
        turn += 1

    winner = a if a.is_alive() else b
    print(f"\nПобедитель: {winner.name}!")


if __name__ == "__main__":
    parade()
    duel(FireLizard("Искр"), WaterCreature("Капля"))
