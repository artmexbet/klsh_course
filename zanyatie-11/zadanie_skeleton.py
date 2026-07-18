# ЗАДАНИЕ. Замени флаги режимов на объекты-состояния (State).


class State:
    name = "состояние"

    def handle(self, game, command):
        print("Команда сейчас недоступна.")


class MenuState(State):
    name = "Меню"

    def handle(self, game, command):
        # TODO: "start" -> game.set_state(BattleState())
        # TODO: "quit"  -> game.set_state(GameOverState())
        # TODO: иначе   -> подсказать доступные команды
        pass


# TODO: сделай BattleState:  "attack" -> GameOverState, "run" -> MenuState
# TODO: сделай GameOverState: любая команда -> "Игра окончена."


class Game:
    def __init__(self):
        self.state = MenuState()

    def set_state(self, state):
        self.state = state
        print(f"  [режим: {state.name}]")

    def handle(self, command):
        # TODO: делегируй текущему состоянию: self.state.handle(self, command)
        pass


# --- Проверка ---
if __name__ == "__main__":
    game = Game()
    for command in ["attack", "start", "attack"]:
        print(f"> {command}")
        game.handle(command)
