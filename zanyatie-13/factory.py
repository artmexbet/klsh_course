# Стартовый каркас: фабрика существ (паттерн Factory, занятие 7).
# Добавить новый вид = одна строка в BLUEPRINTS.

from creature import Creature


class CreatureFactory:
    BLUEPRINTS = {
        "Огнелис":   {"hp": 28, "element": "Огонь"},
        "Водоплюх":  {"hp": 34, "element": "Вода"},
        "Листожук":  {"hp": 31, "element": "Трава"},
        "Крылокрыс": {"hp": 20, "element": "Обычный"},
        # TODO(проект): добавь свои виды здесь
    }

    def create(self, species, name=None):
        if species not in self.BLUEPRINTS:
            raise ValueError(f"Неизвестный вид: {species}")
        blueprint = self.BLUEPRINTS[species]
        creature_name = name if name else species
        return Creature(creature_name, species, blueprint["hp"], blueprint["element"])

    def create_wild(self, species):
        return self.create(species, name=f"Дикий {species}")
