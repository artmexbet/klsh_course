# ЗАДАНИЕ. Спрячь данные существа (инкапсуляция) и защити кошелёк.
# Заполни места с TODO.


def clamp(value, low=0, high=100):
    # TODO: верни value, загнанное в диапазон [low, high]
    #       подсказка: сначала min(...), потом max(...)
    pass


class Creature:
    def __init__(self, name, species):
        self.name = name
        self.species = species
        # TODO: сделай поля приватными: _hunger, _energy, _happiness = 50
        pass

    # TODO: добавь свойство @property hunger — только чтение, верни self._hunger
    # TODO: то же самое для energy и happiness

    def feed(self):
        # TODO: _hunger уменьши на 20, _happiness увеличь на 5;
        #       каждое значение прогони через clamp(...)
        pass

    def play(self):
        # TODO: _happiness +15, _energy -15, _hunger +10 (всё через clamp)
        pass

    def rest(self):
        # TODO: _energy +30, _hunger +5 (через clamp)
        pass

    def status(self):
        # TODO: распечатай имя, вид и характеристики
        pass


class Wallet:
    def __init__(self, gold=0):
        # TODO: сохрани золото в self._gold
        pass

    # TODO: свойство @property gold — только чтение

    def earn(self, amount):
        # TODO: если amount < 0 — откажись; иначе прибавь к золоту
        pass

    def spend(self, amount):
        # TODO: если денег не хватает — верни False и сообщи об этом;
        #       иначе спиши сумму и верни True
        pass


# --- Проверка (менять не нужно) ---
if __name__ == "__main__":
    pet = Creature("Искр", "Огнелис")
    for _ in range(10):
        pet.feed()
    pet.status()   # голод НЕ должен уйти ниже 0
