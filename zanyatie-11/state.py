# РЕШЕНИЕ — паттерн State. Каждый режим игры — отдельный класс-состояние.
# Game держит текущее состояние и делегирует ему; состояние само знает переходы.


class State:
    """Базовое состояние. Наследники задают своё поведение."""
    name = "состояние"

    def handle(self, game, command):
        print("Команда сейчас недоступна.")


class MenuState(State):
    name = "Меню"

    def handle(self, game, command):
        if command == "start":
            print("Начинаем бой!")
            game.set_state(BattleState())
        elif command == "quit":
            print("Выход из игры.")
            game.set_state(GameOverState())
        else:
            print("В меню: доступно 'start' или 'quit'.")


class BattleState(State):
    name = "Бой"

    def handle(self, game, command):
        if command == "attack":
            print("Ты атакуешь! Враг повержен, ты победил.")
            game.set_state(GameOverState())
        elif command == "run":
            print("Ты сбежал обратно в меню.")
            game.set_state(MenuState())
        else:
            print("В бою: доступно 'attack' или 'run'.")


class GameOverState(State):
    name = "Конец игры"

    def handle(self, game, command):
        print("Игра окончена. Перезапусти программу, чтобы сыграть снова.")


class Game:
    def __init__(self):
        self.state = MenuState()      # начинаем в меню

    def set_state(self, state):
        self.state = state
        print(f"  [режим: {state.name}]")

    def is_over(self):
        return isinstance(self.state, GameOverState)

    def handle(self, command):
        self.state.handle(self, command)   # делегируем текущему состоянию


if __name__ == "__main__":
    game = Game()
    print(f"[режим: {game.state.name}]")
    for command in ["attack", "start", "attack"]:
        print(f"> {command}")
        game.handle(command)
