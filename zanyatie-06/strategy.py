# РЕШЕНИЕ — паттерн Strategy. Каждый приём боя — отдельный класс.
# Существо (контекст) держит приём и делегирует ему атаку.

# --- таблица превосходства стихий: кто кого бьёт сильнее ---
STRONG_AGAINST = {"Огонь": "Трава", "Трава": "Вода", "Вода": "Огонь"}


def effectiveness(attack_element, target_element):
    """1.5, если стихия атаки сильна против цели, иначе 1.0. Правило в одном месте."""
    if STRONG_AGAINST.get(attack_element) == target_element:
        return 1.5
    return 1.0


class AttackStrategy:
    """Интерфейс приёма. Конкретные приёмы меняют name / element / base_damage."""
    name = "приём"
    element = "Обычный"
    base_damage = 5

    def execute(self, attacker, target):
        mult = effectiveness(self.element, target.element)
        dmg = int(self.base_damage * mult)
        print(f"{attacker.name} применяет: {self.name}!")
        if mult > 1:
            print("  Супер-эффективно!")
        target.take_damage(dmg)
        print(f"  {target.name} получает {dmg} урона (hp={target.hp})")


class Punch(AttackStrategy):
    name = "Удар лапой"
    element = "Обычный"
    base_damage = 8


class Fireball(AttackStrategy):
    name = "Огненный шар"
    element = "Огонь"
    base_damage = 12


class WaterJet(AttackStrategy):
    name = "Водомёт"
    element = "Вода"
    base_damage = 10


class LeafStorm(AttackStrategy):
    name = "Листопад"
    element = "Трава"
    base_damage = 11


class Creature:
    def __init__(self, name, hp, element, attack_strategy):
        self.name = name
        self.hp = hp
        self.element = element
        self.attack_strategy = attack_strategy   # приём можно подменить в любой момент

    def take_damage(self, amount):
        self.hp = max(0, self.hp - amount)

    def is_alive(self):
        return self.hp > 0

    def attack(self, target):
        # контекст не знает, какой это приём — просто делегирует
        self.attack_strategy.execute(self, target)

    def set_attack(self, attack_strategy):
        self.attack_strategy = attack_strategy


if __name__ == "__main__":
    fox = Creature("Искр", 30, "Огонь", Fireball())
    bug = Creature("Шуршик", 30, "Трава", LeafStorm())
    fox.attack(bug)          # Огонь силён против Травы
    fox.set_attack(Punch())  # меняем приём на лету
    fox.attack(bug)
