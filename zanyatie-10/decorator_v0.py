# ЗАРИСОВКА v0 — под каждое сочетание баффов свой класс. Комбинаторный взрыв.
#
# Здесь только Огненный шар и два баффа — уже четыре класса.
# А ведь то же нужно для Водомёта, Удара, Листопада... и всех их сочетаний.


class Fireball:
    def power(self):
        return 12

    def describe(self):
        return "Огненный шар"


class PoweredFireball:
    def power(self):
        return 17

    def describe(self):
        return "усиленный Огненный шар"


class PoisonFireball:
    def power(self):
        return 14

    def describe(self):
        return "ядовитый Огненный шар"


class PoweredPoisonFireball:
    def power(self):
        return 19

    def describe(self):
        return "ядовитый усиленный Огненный шар"


if __name__ == "__main__":
    for attack in [Fireball(), PoweredFireball(), PoisonFireball(), PoweredPoisonFireball()]:
        print(f"{attack.describe()} — урон {attack.power()}")


# ВОПРОСЫ ДЛЯ РАЗБОРА:
# 1. Сколько классов нужно на 4 приёма и 3 баффа со всеми сочетаниями?
# 2. Урон 17 и 19 — снова "магические числа". Откуда они берутся?
# 3. Как добавлять баффы по одному, не создавая класс под каждую комбинацию?
