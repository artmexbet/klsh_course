# ЗАДАНИЕ. Собери фабрику существ: одно место, где известно, как создавать каждый вид.


class Creature:
    def __init__(self, name, species, hp, element):
        self.name = name
        self.species = species
        self.hp = hp
        self.element = element

    def __str__(self):
        return f"{self.name} ({self.species}, {self.element}, hp={self.hp})"


class CreatureFactory:
    # TODO: заполни реестр "чертежей" — единственный источник правды о видах
    BLUEPRINTS = {
        "Огнелис": {"hp": 28, "element": "Огонь"},
        # TODO: добавь Водоплюх (34, Вода), Листожук (31, Трава), Крылокрыс (20, Обычный)
    }

    def create(self, species, name=None):
        # TODO: если species нет в BLUEPRINTS — подними ошибку ValueError
        # TODO: возьми чертёж вида; если name не задан — используй сам вид как имя
        # TODO: верни Creature(имя, вид, hp из чертежа, element из чертежа)
        pass

    def create_wild(self, species):
        # TODO: верни существо с именем "Дикий <species>"
        pass


# --- Проверка ---
if __name__ == "__main__":
    factory = CreatureFactory()
    print(factory.create("Огнелис", name="Искр"))
