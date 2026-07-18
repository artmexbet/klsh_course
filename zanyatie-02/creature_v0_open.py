# ЗАРИСОВКА v0 — существо с ОТКРЫТЫМИ данными (как в занятии 1).
#
# Класс работает, но снаружи ничто не мешает испортить характеристики.
# Запусти и посмотри, как легко сломать существо.


class Creature:
    def __init__(self, name, species):
        self.name = name
        self.species = species
        self.hunger = 50
        self.energy = 50
        self.happiness = 50

    def feed(self):
        self.hunger -= 20
        self.happiness += 5

    def status(self):
        print(f"{self.name} ({self.species}): "
              f"голод={self.hunger}, энергия={self.energy}, настроение={self.happiness}")


# --- Демонстрация ПРОБЛЕМЫ ---
pet = Creature("Искр", "Огнелис")

# Кормим 10 раз подряд...
for _ in range(10):
    pet.feed()
pet.status()   # голод = -150 (?!) "переел до отрицательного голода"

# А теперь кто-то присвоил полям полную чушь напрямую:
pet.happiness = 99999
pet.energy = -40
pet.status()   # состояние сломано, а игра даже не заметила


# ВОПРОСЫ ДЛЯ РАЗБОРА:
# 1. Кто должен был не дать голоду уйти ниже 0 — тот, кто вызвал feed, или сам класс?
# 2. Строка pet.happiness = 99999 вообще не должна быть возможна. Как это запретить?
# 3. Правило "0..100" сейчас не записано нигде. Где ему место?
