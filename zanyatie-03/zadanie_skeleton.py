# ЗАДАНИЕ. Собери "семью" классов через наследование.
# Заполни места с TODO.


class Creature:
    """Базовый вид: общее для всех существ."""

    def __init__(self, name, hp=30):
        # TODO: сохрани name и hp; задай self.element = "Обычный"
        pass

    def is_alive(self):
        # TODO: верни True, если hp > 0
        pass

    def take_damage(self, amount):
        # TODO: уменьши hp на amount, но не ниже 0
        pass

    def sound(self):
        print(f"{self.name}: ...")

    def special(self):
        print(f"{self.name} просто бьётся.")


class FireLizard(Creature):        # Огнелис
    def __init__(self, name):
        # TODO: вызови super().__init__(name, hp=28) и задай self.element = "Огонь"
        pass

    # TODO: переопредели sound() и special() по-огненному


# TODO: по образцу FireLizard сделай классы:
#   WaterCreature (Водоплюх, стихия "Вода", hp=34)
#   GrassBug      (Листожук, стихия "Трава", hp=31)


# --- Проверка (когда добавишь все виды — расширь список) ---
if __name__ == "__main__":
    team = [FireLizard("Искр")]   # TODO: добавь Водоплюха и Листожука
    for c in team:
        c.sound()
        c.special()
