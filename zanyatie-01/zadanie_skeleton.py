# ЗАДАНИЕ. Заготовка — допиши код там, где стоит TODO.
# Когда закончишь, запусти файл (Shift+F10): внизу уже есть маленькая проверка.


class Creature:
    def __init__(self, name, species):
        # TODO: сохрани имя и вид в self.name и self.species
        # TODO: задай стартовые характеристики: hunger, energy, happiness = 50
        pass

    def feed(self):
        """Покормить: голод -20, настроение +5."""
        # TODO
        pass

    def play(self):
        """Поиграть: настроение +15, энергия -15, голод +10."""
        # TODO
        pass

    def rest(self):
        """Отдохнуть: энергия +30, голод +5."""
        # TODO
        pass

    def status(self):
        """Напечатать имя, вид и все три характеристики."""
        # TODO
        pass


# --- Проверка (менять не нужно) ---
if __name__ == "__main__":
    pet = Creature("Искр", "Огнелис")
    pet.feed()
    pet.play()
    pet.status()
