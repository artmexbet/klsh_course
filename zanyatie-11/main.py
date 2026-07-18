# Демо: мини-игра на состояниях. Команды зависят от режима.
# Попробуй в меню написать 'attack' — состояние подскажет, что так нельзя.
#
# Команды: start / quit (в меню), attack / run (в бою).

from state import Game


def main():
    game = Game()
    print("=== Мини-игра на состояниях ===")
    print(f"[режим: {game.state.name}]  (команды: start / quit)")

    while not game.is_over():
        command = input("> ").strip().lower()
        game.handle(command)

    print("Спасибо за игру!")


if __name__ == "__main__":
    main()
