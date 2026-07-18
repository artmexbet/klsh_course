# РЕШЕНИЕ — существо ПРЯЧЕТ свои данные (инкапсуляция).
#
# Характеристики всегда остаются в диапазоне 0..100, что бы ни делали снаружи.
# Правило "0..100" живёт в ОДНОМ месте — в функции clamp().


def clamp(value, low=0, high=100):
    """Загнать число в диапазон [low, high]."""
    return max(low, min(high, value))


class Creature:
    def __init__(self, name, species):
        self.name = name
        self.species = species
        # Подчёркивание = "внутреннее, снаружи руками не трогать".
        self._hunger = 50
        self._energy = 50
        self._happiness = 50

    # --- Доступ на ЧТЕНИЕ: посмотреть можно, присвоить мусор — нельзя ---
    @property
    def hunger(self):
        return self._hunger

    @property
    def energy(self):
        return self._energy

    @property
    def happiness(self):
        return self._happiness

    # --- Действия сами следят, чтобы значения не вылезли за 0..100 ---
    def feed(self):
        self._hunger = clamp(self._hunger - 20)
        self._happiness = clamp(self._happiness + 5)

    def play(self):
        self._happiness = clamp(self._happiness + 15)
        self._energy = clamp(self._energy - 15)
        self._hunger = clamp(self._hunger + 10)

    def rest(self):
        self._energy = clamp(self._energy + 30)
        self._hunger = clamp(self._hunger + 5)

    def status(self):
        print(f"{self.name} ({self.species})")
        print(f"  голод:      {self._hunger}")
        print(f"  энергия:    {self._energy}")
        print(f"  настроение: {self._happiness}")


if __name__ == "__main__":
    pet = Creature("Искр", "Огнелис")
    for _ in range(10):
        pet.feed()
    pet.status()          # голод НЕ ушёл ниже 0 — существо под защитой

    # Попробуем сломать снаружи:
    try:
        pet.hunger = -50   # свойство только для чтения → будет ошибка
    except AttributeError:
        print("\nНельзя напрямую присвоить hunger — данные под защитой!")
