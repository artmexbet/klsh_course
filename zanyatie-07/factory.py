# РЕШЕНИЕ — паттерн Factory. Всё про создание существ собрано в одном месте.


class Creature:
    def __init__(self, name, species, hp, element):
        self.name = name
        self.species = species
        self.hp = hp
        self.element = element

    def __str__(self):
        return f"{self.name} ({self.species}, {self.element}, hp={self.hp})"


class CreatureFactory:
    """Фабрика существ. Знает "чертёж" каждого вида — единственный источник правды."""

    BLUEPRINTS = {
        "Огнелис":   {"hp": 28, "element": "Огонь"},
        "Водоплюх":  {"hp": 34, "element": "Вода"},
        "Листожук":  {"hp": 31, "element": "Трава"},
        "Крылокрыс": {"hp": 20, "element": "Обычный"},
        # добавить новый вид = ОДНА строка здесь, и всё
    }

    def create(self, species, name=None):
        if species not in self.BLUEPRINTS:
            raise ValueError(f"Неизвестный вид: {species}")
        blueprint = self.BLUEPRINTS[species]
        creature_name = name if name else species
        return Creature(creature_name, species, blueprint["hp"], blueprint["element"])

    def create_wild(self, species):
        return self.create(species, name=f"Дикий {species}")


if __name__ == "__main__":
    factory = CreatureFactory()
    print(factory.create("Огнелис", name="Искр"))
    print(factory.create_wild("Листожук"))
