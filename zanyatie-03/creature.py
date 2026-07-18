# РЕШЕНИЕ — базовый класс Creature и наследники под каждый вид.
#
# Новый вид = новый маленький класс. Старые классы трогать не надо.


class Creature:
    """Базовый вид: то общее, что есть у любого существа."""

    def __init__(self, name, hp=30):
        self.name = name
        self.hp = hp
        self.element = "Обычный"

    def is_alive(self):
        return self.hp > 0

    def take_damage(self, amount):
        self.hp = max(0, self.hp - amount)

    def sound(self):
        print(f"{self.name}: ...")            # базовый звук, наследники переопределят

    def special(self):
        print(f"{self.name} просто бьётся.")


class FireLizard(Creature):                   # Огнелис
    def __init__(self, name):
        super().__init__(name, hp=28)         # super() — конструктор родителя
        self.element = "Огонь"

    def sound(self):
        print(f"{self.name}: Фырк-фырк! (сыплются искры)")

    def special(self):
        print(f"{self.name} пускает ОГНЕННЫЙ ШАР!")


class WaterCreature(Creature):                # Водоплюх
    def __init__(self, name):
        super().__init__(name, hp=34)
        self.element = "Вода"

    def sound(self):
        print(f"{self.name}: Буль-буль...")

    def special(self):
        print(f"{self.name} бьёт ВОДОМЁТОМ!")


class GrassBug(Creature):                     # Листожук
    def __init__(self, name):
        super().__init__(name, hp=31)
        self.element = "Трава"

    def sound(self):
        print(f"{self.name}: Шшш — шелест листьев")

    def special(self):
        print(f"{self.name} устраивает ЛИСТОПАД!")


if __name__ == "__main__":
    # ПОЛИМОРФИЗМ: один и тот же цикл, но каждый ведёт себя по-своему.
    team = [FireLizard("Искр"), WaterCreature("Капля"), GrassBug("Шуршик")]
    for c in team:
        c.sound()
        c.special()
        print(f"  стихия: {c.element}, hp: {c.hp}")
        print()
