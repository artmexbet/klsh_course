# РЕШЕНИЕ — паттерн Decorator. Баффы навешиваются на приём слоями-обёртками.


class Attack:
    """Базовый приём — компонент."""
    def __init__(self, name, power):
        self._name = name
        self._power = power

    def power(self):
        return self._power

    def describe(self):
        return self._name


class AttackDecorator(Attack):
    """Базовый декоратор: оборачивает другой приём и по умолчанию повторяет его."""
    def __init__(self, wrapped):
        self._wrapped = wrapped

    def power(self):
        return self._wrapped.power()

    def describe(self):
        return self._wrapped.describe()


class PowerUp(AttackDecorator):
    def power(self):
        return self._wrapped.power() + 5

    def describe(self):
        return "усиленный " + self._wrapped.describe()


class Poison(AttackDecorator):
    def power(self):
        return self._wrapped.power() + 2

    def describe(self):
        return "ядовитый " + self._wrapped.describe()


class Flaming(AttackDecorator):
    def power(self):
        return self._wrapped.power() + 3

    def describe(self):
        return self._wrapped.describe() + " в огне"


if __name__ == "__main__":
    fireball = Attack("Огненный шар", 12)
    print(fireball.describe(), "-", fireball.power())

    # обвешиваем слоями — в любом сочетании, без новых классов на комбинацию:
    nasty = Poison(PowerUp(fireball))
    print(nasty.describe(), "-", nasty.power())   # ядовитый усиленный Огненный шар - 19

    combo = Flaming(Poison(PowerUp(Attack("Удар", 8))))
    print(combo.describe(), "-", combo.power())
