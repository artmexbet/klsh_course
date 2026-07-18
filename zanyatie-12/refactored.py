# refactored.py — один из возможных "вылеченных" вариантов messy_v0.py.
#
# Суть занятия: подобрать инструмент под задачу и НЕ переусложнять.
# Обрати внимание: полноценный Strategy для приёмов здесь избыточен — они отличаются
# только числом, поэтому хватает словаря. А синглтон-счётчик мы просто убрали.

import random

# --- Враги: простая фабрика на реестре (вместо if/elif), занятие 7 ---
ENEMY_BLUEPRINTS = {
    "гоблин":  {"name": "Гоблин", "hp": 20, "power": 6},
    "орк":     {"name": "Орк", "hp": 30, "power": 9},
    "слизень": {"name": "Слизень", "hp": 15, "power": 4},
}


def make_enemy(kind):
    blueprint = ENEMY_BLUEPRINTS.get(kind, {"name": "Кто-то", "hp": 10, "power": 3})
    return dict(blueprint)   # копия, чтобы разные бои не делили один словарь


# --- Приёмы: полный Strategy тут перебор. Разница только в базовом уроне, ---
# --- поэтому словарь + одна формула (DRY), занятие 5. ---
MOVE_DAMAGE = {"удар": 5, "огонь": 8, "лёд": 7}
DEFAULT_DAMAGE = 2
RANDOM_BONUS = 3


def roll_damage(move):
    base = MOVE_DAMAGE.get(move, DEFAULT_DAMAGE)
    return base + random.randint(0, RANDOM_BONUS)


class Shop:
    """Отдельная ответственность — магазин (SRP, занятие 4)."""
    def __init__(self):
        self.items = {"Зелье": 25, "Мяч": 15}

    def buy(self, gold, item):
        print("--- Магазин ---")
        if item not in self.items:
            print("Нет товара")
            return gold
        price = self.items[item]
        if price > gold:
            print("Мало золота")
            return gold
        gold -= price
        print(f"Куплено {item}, осталось {gold}")
        return gold


class Battle:
    """Отдельная ответственность — бой. Счётчик боёв — просто число, без синглтона."""
    def __init__(self):
        self.count = 0

    def fight(self, kind, move):
        self.count += 1
        enemy = make_enemy(kind)
        print(f"Бой №{self.count} против {enemy['name']}")
        dmg = roll_damage(move)
        enemy["hp"] -= dmg
        print(f"Ты бьёшь ({move}) на {dmg}, у врага {max(0, enemy['hp'])} hp")


if __name__ == "__main__":
    gold = 50
    shop = Shop()
    battle = Battle()
    gold = shop.buy(gold, "Зелье")
    battle.fight("орк", "огонь")
    battle.fight("слизень", "удар")
