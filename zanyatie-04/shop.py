# Магазин — отдельный класс.
# Одна забота: что продаётся, по чём, и как это продать тренеру.


class Shop:
    def __init__(self):
        self.items = {"Лакомство": 10, "Зелье": 25, "Мяч": 15}

    def show(self):
        print("\n=== МАГАЗИН ===")
        for item, price in self.items.items():
            print(f"  {item} — {price} золота")

    def sell(self, trainer, item):
        """Продать товар тренеру. Вернёт True при успехе."""
        if item not in self.items:
            print("Нет такого товара.")
            return False
        price = self.items[item]
        if not trainer.can_afford(price):
            print("Не хватает золота.")
            return False
        trainer.pay(price)
        print(f"Куплено: {item}. Осталось золота: {trainer.gold}")
        return True
