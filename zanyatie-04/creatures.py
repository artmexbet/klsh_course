# Данные существа — отдельный маленький класс.
# Одна забота: хранить состояние существа и уметь получать урон.


class Creature:
    def __init__(self, name, species, hp=30):
        self.name = name
        self.species = species
        self.hp = hp

    def is_alive(self):
        return self.hp > 0

    def take_damage(self, amount):
        self.hp = max(0, self.hp - amount)
