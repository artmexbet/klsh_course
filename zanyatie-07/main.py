# Демо: одна фабрика создаёт и стартовое существо, и случайного дикого врага.
# Обрати внимание: код ниже НЕ знает hp и стихий видов — это знает только фабрика.

import random

from factory import CreatureFactory


def main():
    factory = CreatureFactory()

    print("=== Твой стартовый напарник ===")
    starter = factory.create("Огнелис", name="Искр")
    print(starter)

    print("\n=== В высокой траве кто-то шевелится... ===")
    species = random.choice(list(CreatureFactory.BLUEPRINTS))
    wild = factory.create_wild(species)
    print("Появился:", wild)


if __name__ == "__main__":
    main()
