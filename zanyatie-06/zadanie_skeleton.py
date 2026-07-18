# ЗАДАНИЕ. Вынеси приёмы боя в отдельные классы-стратегии.


class AttackStrategy:
    """Общий интерфейс приёма. Наследники меняют name и base_damage."""
    name = "приём"
    base_damage = 5

    def execute(self, attacker, target):
        # TODO: напечатать "<attacker.name> применяет: <self.name>!"
        # TODO: нанести цели урон: target.take_damage(self.base_damage)
        # TODO: напечатать, сколько hp осталось у цели
        pass


# TODO: сделай классы приёмов, меняя name и base_damage:
#   Punch      — "Удар лапой", 8
#   Fireball   — "Огненный шар", 12
#   WaterJet   — "Водомёт", 10
#   LeafStorm  — "Листопад", 11


class Creature:
    def __init__(self, name, hp, attack_strategy):
        self.name = name
        self.hp = hp
        # TODO: сохрани приём в self.attack_strategy
        pass

    def take_damage(self, amount):
        self.hp = max(0, self.hp - amount)

    def attack(self, target):
        # TODO: делегируй приёму: self.attack_strategy.execute(self, target)
        pass

    def set_attack(self, attack_strategy):
        # TODO: подмени приём
        pass


# --- Проверка (раскомментируй, когда сделаешь приёмы) ---
if __name__ == "__main__":
    # fox = Creature("Искр", 30, Fireball())
    # bug = Creature("Шуршик", 30, LeafStorm())
    # fox.attack(bug)
    # fox.set_attack(Punch())
    # fox.attack(bug)
    pass
