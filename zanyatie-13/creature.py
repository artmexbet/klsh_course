# Стартовый каркас: класс существа. Одна ответственность — данные существа.

class Creature:
    def __init__(self, name, species, hp, element):
        self.name = name
        self.species = species
        self.hp = hp
        self.element = element

    def is_alive(self):
        return self.hp > 0

    def take_damage(self, amount):
        self.hp = max(0, self.hp - amount)

    def __str__(self):
        return f"{self.name} ({self.species}, {self.element}, hp={self.hp})"
