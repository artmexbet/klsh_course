# ЗАРИСОВКА v0 — "наивная" версия БЕЗ классов.
#
# Существо здесь описано обычным СЛОВАРЁМ, а поведение (покормить, поиграть...) —
# это отдельные ФУНКЦИИ, которым каждый раз надо передавать этот словарь.
#
# Оно работает. Запусти файл и посмотри. А на занятии разберёмся, что тут неудобно.


def make_creature(name, species):
    """Создать новое существо — вернуть словарь с его характеристиками."""
    return {
        "name": name,
        "species": species,
        "hunger": 50,      # 0 — сыт, 100 — очень голоден
        "energy": 50,      # 0 — без сил, 100 — полон сил
        "happiness": 50,   # 0 — грустит, 100 — счастлив
    }


def feed(creature):
    """Покормить: голод падает, настроение чуть растёт."""
    creature["hunger"] = creature["hunger"] - 20
    creature["happiness"] = creature["happiness"] + 5


def play(creature):
    """Поиграть: весело, но тратит силы и нагуливает аппетит."""
    creature["happiness"] = creature["happiness"] + 15
    creature["energy"] = creature["energy"] - 15
    creature["hunger"] = creature["hunger"] + 10


def rest(creature):
    """Отдохнуть: восстанавливает силы, слегка растёт голод."""
    creature["energy"] = creature["energy"] + 30
    creature["hunger"] = creature["hunger"] + 5


def status(creature):
    """Показать текущее состояние существа."""
    print(creature["name"], "(" + creature["species"] + ")")
    print("  голод:     ", creature["hunger"])
    print("  энергия:   ", creature["energy"])
    print("  настроение:", creature["happiness"])


# --- Демонстрация ---
spark = make_creature("Искр", "Огнелис")
feed(spark)
play(spark)
status(spark)


# ВОПРОСЫ ДЛЯ РАЗБОРА НА ЗАНЯТИИ:
# 1. Данные (словарь) и поведение (функции) живут отдельно друг от друга.
# 2. Каждую функцию надо кормить словарём: feed(spark), play(spark), status(spark).
# 3. Легко опечататься в ключе: creature["hunber"] — Python не подскажет заранее.
# 4. Значения ничем не защищены: голод может стать -30 или 9999 (проверь сам!).
# 5. А если существ станет сто? Как их хранить и не запутаться?
