# Данные игрока — отдельный класс.
# Одна забота: хранить имя, золото и существа игрока. Ничего не печатает и не считает бой.


class Trainer:
    def __init__(self, name, gold=50):
        self.name = name
        self.gold = gold
        self.creatures = []

    def can_afford(self, price):
        return price <= self.gold

    def pay(self, price):
        self.gold -= price
