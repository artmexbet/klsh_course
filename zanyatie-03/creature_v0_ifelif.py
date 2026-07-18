# ЗАРИСОВКА v0 — все виды существ втиснуты в ОДИН класс через if/elif по species.
#
# Работает, но добавить новый вид = править КАЖДЫЙ метод.
# А методы разбухают тем сильнее, чем больше видов.


class Creature:
    def __init__(self, name, species):
        self.name = name
        self.species = species
        self.hp = 30

    def sound(self):
        if self.species == "Огнелис":
            print(f"{self.name}: Фырк-фырк! (сыплются искры)")
        elif self.species == "Водоплюх":
            print(f"{self.name}: Буль-буль...")
        elif self.species == "Листожук":
            print(f"{self.name}: Шшш — шелест листьев")
        else:
            print(f"{self.name}: ...")

    def special(self):
        if self.species == "Огнелис":
            print(f"{self.name} пускает ОГНЕННЫЙ ШАР!")
        elif self.species == "Водоплюх":
            print(f"{self.name} бьёт ВОДОМЁТОМ!")
        elif self.species == "Листожук":
            print(f"{self.name} устраивает ЛИСТОПАД!")
        else:
            print(f"{self.name} просто бьётся.")


# А теперь представь, что видов стало 15, а таких методов — десяток...
team = [
    Creature("Искр", "Огнелис"),
    Creature("Капля", "Водоплюх"),
    Creature("Шуршик", "Листожук"),
]
for c in team:
    c.sound()
    c.special()


# ВОПРОСЫ ДЛЯ РАЗБОРА:
# 1. Чтобы добавить вид "Крылокрыс", сколько методов надо изменить?
# 2. Один и тот же список "if species ==" повторяется в каждом методе. Это запах?
# 3. Данные вида (какой у него hp, стихия) нигде не заданы отдельно. Где им место?
