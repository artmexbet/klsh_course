# messy_v0.py — МАСТЕРСКАЯ РЕФАКТОРИНГА.
#
# Здесь специально спрятано НЕСКОЛЬКО проблем сразу. Твоя задача — поставить диагноз
# (какой запах) и решить, ЧЕМ лечить. Важно: одно из «лечений» — это УБРАТЬ лишний
# паттерн, который тут ни к чему.

import random


# Счётчик боёв зачем-то сделали синглтоном... хотя он нужен в одном месте.
class BattleCounter:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.count = 0
        return cls._instance


class GameManager:
    def __init__(self):
        self.gold = 50
        self.shop = {"Зелье": 25, "Мяч": 15}

    # магазин + печать + правила — всё в одном менеджере
    def buy(self, item):
        print("--- Магазин ---")
        if item not in self.shop:
            print("Нет товара")
            return
        price = self.shop[item]
        if price > self.gold:
            print("Мало золота")
            return
        self.gold -= price
        print(f"Куплено {item}, осталось {self.gold}")

    # создание врага через if/elif
    def make_enemy(self, kind):
        if kind == "гоблин":
            return {"name": "Гоблин", "hp": 20, "power": 6}
        elif kind == "орк":
            return {"name": "Орк", "hp": 30, "power": 9}
        elif kind == "слизень":
            return {"name": "Слизень", "hp": 15, "power": 4}
        else:
            return {"name": "Кто-то", "hp": 10, "power": 3}

    # выбор приёма через if/elif + повторяющийся "+ random.randint(0, 3)"
    def hero_hit(self, move, enemy):
        if move == "удар":
            dmg = 5 + random.randint(0, 3)
        elif move == "огонь":
            dmg = 8 + random.randint(0, 3)
        elif move == "лёд":
            dmg = 7 + random.randint(0, 3)
        else:
            dmg = 2 + random.randint(0, 3)
        enemy["hp"] -= dmg
        print(f"Ты бьёшь ({move}) на {dmg}, у врага {max(0, enemy['hp'])} hp")

    def battle(self, kind, move):
        BattleCounter().count += 1
        enemy = self.make_enemy(kind)
        print(f"Бой №{BattleCounter().count} против {enemy['name']}")
        self.hero_hit(move, enemy)


if __name__ == "__main__":
    g = GameManager()
    g.buy("Зелье")
    g.battle("орк", "огонь")
    g.battle("слизень", "удар")
