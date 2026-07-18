# Game после разбиения — ТОНКИЙ ОРКЕСТРАТОР.
# Одна забота: показать меню и связать вместе Trainer, Shop и Battle.
# Логики магазина и боя здесь больше нет — она уехала в свои классы.

from trainer import Trainer
from shop import Shop
from battle import Battle
from creatures import Creature


class Game:
    def __init__(self):
        self.trainer = None
        self.shop = Shop()
        self.battle = Battle()

    def start(self):
        name = input("Как тебя зовут, тренер? ").strip() or "Тренер"
        self.trainer = Trainer(name)
        self.trainer.creatures.append(Creature("Искр", "Огнелис"))
        print(f"Привет, {name}! Тебе выдан Огнелис по имени Искр.")
        self.loop()

    def loop(self):
        while True:
            print("\n=== ГЛАВНОЕ МЕНЮ ===")
            print("1) мои существа   2) магазин   3) бой   4) выход")
            choice = input("> ").strip()
            if choice == "1":
                self.show_creatures()
            elif choice == "2":
                self.shop.show()
                item = input("Что купить? (Enter — выйти) ").strip()
                if item:
                    self.shop.sell(self.trainer, item)
            elif choice == "3":
                self.run_battle()
            elif choice == "4":
                print("Пока!")
                break
            else:
                print("Не понял.")

    def show_creatures(self):
        print(f"\nЗолото: {self.trainer.gold}")
        for c in self.trainer.creatures:
            print(f"  {c.name} ({c.species}), hp={c.hp}")

    def run_battle(self):
        if not self.trainer.creatures:
            print("Нет существ для боя.")
            return
        hero = self.trainer.creatures[0]
        enemy = Creature("Дикий Крылокрыс", "Крылокрыс", hp=25)
        won = self.battle.fight(hero, enemy)
        if won:
            self.trainer.gold += 20
            print("Победа! +20 золота.")
        else:
            print("Поражение...")
            hero.hp = 30   # "лечим", чтобы игра продолжалась
