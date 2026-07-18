# Демо: собираем приёмы из слоёв-обёрток.
# Ни одного класса под конкретное сочетание — только маленькие декораторы.

from decorator import Attack, PowerUp, Poison, Flaming


def main():
    fireball = Attack("Огненный шар", 12)

    print("=== Один приём, разные слои ===")
    show(fireball)
    show(PowerUp(fireball))
    show(Poison(PowerUp(fireball)))
    show(Flaming(Poison(PowerUp(fireball))))

    print("\n=== Порядок обёрток может влиять на описание ===")
    show(Poison(PowerUp(fireball)))   # ядовитый усиленный Огненный шар
    show(PowerUp(Poison(fireball)))   # усиленный ядовитый Огненный шар


def show(attack):
    print(f"  {attack.describe()} — урон {attack.power()}")


if __name__ == "__main__":
    main()
