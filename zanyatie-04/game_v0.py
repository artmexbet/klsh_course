# ЗАРИСОВКА v0 — БОЖЕСТВЕННЫЙ ОБЪЕКТ (God-object).
#
# Класс Game делает ВООБЩЕ ВСЁ: хранит данные, рисует меню, читает ввод,
# считает бой, торгует в магазине, печатает. Один класс — тысяча забот.
#
# Оно работает. Но попробуй добавить новую функцию или найти баг в бою — измучаешься.

import random


class Game:
    def __init__(self):
        # --- данные игры ---
        self.player_name = ""
        self.gold = 50
        self.creatures = []   # существа игрока (обычные словари)
        self.shop_items = {"Лакомство": 10, "Зелье": 25, "Мяч": 15}

    def start(self):
        self.player_name = input("Как тебя зовут, тренер? ").strip() or "Тренер"
        self.creatures.append({"name": "Искр", "species": "Огнелис", "hp": 30})
        print(f"Привет, {self.player_name}! Тебе выдан Огнелис по имени Искр.")
        self.main_loop()

    def main_loop(self):
        while True:
            print("\n=== ГЛАВНОЕ МЕНЮ ===")
            print("1) мои существа   2) магазин   3) бой   4) выход")
            choice = input("> ").strip()
            if choice == "1":
                self.show_creatures()
            elif choice == "2":
                self.shop()
            elif choice == "3":
                self.battle()
            elif choice == "4":
                print("Пока!")
                break
            else:
                print("Не понял.")

    def show_creatures(self):
        print(f"\nЗолото: {self.gold}")
        for c in self.creatures:
            print(f"  {c['name']} ({c['species']}), hp={c['hp']}")

    # магазин: и данные, и правила, и печать — всё здесь
    def shop(self):
        print("\n=== МАГАЗИН ===")
        for item, price in self.shop_items.items():
            print(f"  {item} — {price} золота")
        item = input("Что купить? (Enter — выйти) ").strip()
        if item == "":
            return
        if item not in self.shop_items:
            print("Нет такого товара.")
            return
        price = self.shop_items[item]
        if price > self.gold:
            print("Не хватает золота.")
            return
        self.gold -= price
        print(f"Куплено: {item}. Осталось золота: {self.gold}")

    # бой: снова всё в одном методе
    def battle(self):
        if not self.creatures:
            print("Нет существ для боя.")
            return
        my = self.creatures[0]
        enemy = {"name": "Дикий Крылокрыс", "species": "Крылокрыс", "hp": 25}
        print(f"\nБой! {my['name']} против {enemy['name']}")
        while my["hp"] > 0 and enemy["hp"] > 0:
            dmg = random.randint(5, 11)
            enemy["hp"] -= dmg
            print(f"  {my['name']} бьёт на {dmg} (враг hp={max(0, enemy['hp'])})")
            if enemy["hp"] <= 0:
                break
            dmg = random.randint(4, 9)
            my["hp"] -= dmg
            print(f"  {enemy['name']} бьёт на {dmg} (ты hp={max(0, my['hp'])})")
        if my["hp"] > 0:
            self.gold += 20
            print("Победа! +20 золота.")
        else:
            print("Поражение...")
            my["hp"] = 30   # "лечим", чтобы игра продолжалась


if __name__ == "__main__":
    Game().start()


# ВОПРОСЫ ДЛЯ РАЗБОРА:
# 1. Перечисли вслух все зоны ответственности класса Game. Сколько их?
# 2. Чтобы поменять цену "Зелья" и правила боя — в скольких местах ты копаешься?
# 3. Данные существ — снова словари. Мы это уже проходили (занятия 1–2). Что не так?
