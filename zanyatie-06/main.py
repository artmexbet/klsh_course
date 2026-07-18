# Демо: приёмы как стратегии. Показываем суперэффективность стихий
# и главную фишку — смену приёма во время боя.

from strategy import Creature, Punch, Fireball, WaterJet, LeafStorm


def main():
    fox = Creature("Искр", 30, "Огонь", Fireball())
    bug = Creature("Шуршик", 30, "Трава", LeafStorm())

    print("=== Огонь против Травы ===")
    fox.attack(bug)          # Огонь бьёт Траву — супер-эффективно

    print("\n=== Искр меняет приём на Удар лапой ===")
    fox.set_attack(Punch())  # вот зачем нужна стратегия — меняем поведение на лету
    fox.attack(bug)

    print("\n=== А если дать Искру Водомёт? ===")
    fox.set_attack(WaterJet())
    fox.attack(bug)


if __name__ == "__main__":
    main()
