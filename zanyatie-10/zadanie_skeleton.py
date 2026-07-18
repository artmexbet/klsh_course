# ЗАДАНИЕ. Навешивай баффы на приём слоями (Decorator), без класса на каждое сочетание.


class Attack:
    """Базовый приём."""
    def __init__(self, name, power):
        self._name = name
        self._power = power

    def power(self):
        return self._power

    def describe(self):
        return self._name


class AttackDecorator(Attack):
    """Базовый декоратор: оборачивает приём и по умолчанию повторяет его."""
    def __init__(self, wrapped):
        self._wrapped = wrapped

    def power(self):
        # TODO: верни self._wrapped.power()
        pass

    def describe(self):
        # TODO: верни self._wrapped.describe()
        pass


class PowerUp(AttackDecorator):
    # TODO: power() = урон обёрнутого + 5
    # TODO: describe() = "усиленный " + описание обёрнутого
    pass


# TODO: сделай Poison по образцу PowerUp (+2 к урону, "ядовитый ...")


# --- Проверка ---
if __name__ == "__main__":
    fireball = Attack("Огненный шар", 12)
    strong = PowerUp(fireball)
    print(strong.describe(), "-", strong.power())   # усиленный Огненный шар - 17
