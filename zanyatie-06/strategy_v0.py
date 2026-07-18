# ЗАРИСОВКА v0 — приём боя выбирается через if/elif прямо внутри существа.
#
# Работает, но: добавить приём = лезть в attack(); поменять урон огня = искать в if;
# а если появится метод describe_move() — тот же if/elif придётся написать заново.


class Creature:
    def __init__(self, name, hp, move):
        self.name = name
        self.hp = hp
        self.move = move          # строка: "удар" / "огонь" / "вода"

    def attack(self, target):
        if self.move == "удар":
            dmg = 8
            print(f"{self.name} бьёт лапой!")
        elif self.move == "огонь":
            dmg = 12
            print(f"{self.name} пускает огненный шар!")
        elif self.move == "вода":
            dmg = 10
            print(f"{self.name} бьёт водомётом!")
        else:
            dmg = 5
            print(f"{self.name} что-то делает...")
        target.hp = max(0, target.hp - dmg)
        print(f"  {target.name} получает {dmg} (hp={target.hp})")


if __name__ == "__main__":
    a = Creature("Искр", 30, "огонь")
    b = Creature("Шуршик", 30, "удар")
    a.attack(b)
    b.attack(a)


# ВОПРОСЫ ДЛЯ РАЗБОРА:
# 1. Чтобы добавить приём "листопад", какие строки надо тронуть?
# 2. Как поменять приём существа во время боя? Удобно ли это здесь?
# 3. Данные приёма (урон, стихия) размазаны по if. Где им лучше жить?
