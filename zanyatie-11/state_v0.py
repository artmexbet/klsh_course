# ЗАРИСОВКА v0 — режим игры хранится набором ФЛАГОВ.
#
# Флаги легко рассинхронизировать (вдруг два True сразу?), а все переходы
# размазаны по одному большому методу handle().


class Game:
    def __init__(self):
        self.in_menu = True
        self.in_battle = False
        self.game_over = False

    def handle(self, command):
        if self.in_menu:
            if command == "start":
                print("Начинаем бой!")
                self.in_menu = False
                self.in_battle = True
            elif command == "quit":
                print("Выход из игры.")
                self.in_menu = False
                self.game_over = True
            else:
                print("В меню: доступно 'start' или 'quit'.")
        elif self.in_battle:
            if command == "attack":
                print("Ты атакуешь! Враг повержен, ты победил.")
                self.in_battle = False
                self.game_over = True
            elif command == "run":
                print("Ты сбежал обратно в меню.")
                self.in_battle = False
                self.in_menu = True
            else:
                print("В бою: доступно 'attack' или 'run'.")
        elif self.game_over:
            print("Игра окончена.")


if __name__ == "__main__":
    game = Game()
    for command in ["attack", "start", "run", "start", "attack"]:
        print(f"> {command}")
        game.handle(command)


# ВОПРОСЫ ДЛЯ РАЗБОРА:
# 1. Что если по ошибке окажется in_menu=True и in_battle=True одновременно?
# 2. Чтобы добавить режим "Пауза", сколько мест правишь?
# 3. Покажи ВСЕ переходы между режимами. Легко ли их собрать взглядом?
