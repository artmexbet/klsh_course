# Бой — отдельный класс.
# Одна забота: провести схватку двух существ и сказать, кто победил.

import random


class Battle:
    def fight(self, hero, enemy):
        """Провести бой. Вернёт True, если победил hero."""
        print(f"\nБой! {hero.name} против {enemy.name}")
        while hero.is_alive() and enemy.is_alive():
            enemy.take_damage(random.randint(5, 11))
            print(f"  {hero.name} атакует (враг hp={enemy.hp})")
            if not enemy.is_alive():
                break
            hero.take_damage(random.randint(4, 9))
            print(f"  {enemy.name} атакует (ты hp={hero.hp})")
        return hero.is_alive()
