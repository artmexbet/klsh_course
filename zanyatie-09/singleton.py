# РЕШЕНИЕ — паттерн Singleton. Pokedex() всегда возвращает ОДИН и тот же объект.
#
# Помни про ловушки (см. plan.md): это глобальное состояние, его труднее тестировать.


class Pokedex:
    _instance = None            # сюда запомним единственный экземпляр

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.seen = []     # инициализируем ОДИН раз
        return cls._instance

    def register(self, species):
        if species not in self.seen:
            self.seen.append(species)
        print(f"  Покедекс записал: {species} (всего видов: {len(self.seen)})")


if __name__ == "__main__":
    a = Pokedex()
    b = Pokedex()
    print("Это один и тот же объект?", a is b)   # True

    a.register("Огнелис")
    b.register("Водоплюх")
    print("Видно из a:", a.seen)                 # оба вида — экземпляр один
