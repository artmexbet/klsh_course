# Ещё один пример инкапсуляции: кошелёк, где золото НИКОГДА не уходит в минус.
#
# Инвариант (правило, которое всегда истинно): _gold >= 0.
# За него отвечает сам кошелёк, а не тот, кто им пользуется.


class Wallet:
    def __init__(self, gold=0):
        self._gold = gold

    @property
    def gold(self):
        return self._gold

    def earn(self, amount):
        """Заработать золото."""
        if amount < 0:
            print("Заработок не может быть отрицательным.")
            return
        self._gold += amount

    def spend(self, amount):
        """Потратить золото. Вернёт True, если хватило, иначе False."""
        if amount > self._gold:
            print(f"Не хватает золота: нужно {amount}, а есть только {self._gold}.")
            return False
        self._gold -= amount
        return True


if __name__ == "__main__":
    wallet = Wallet(50)
    wallet.earn(30)
    print("Золото:", wallet.gold)   # 80
    wallet.spend(100)               # не хватит — откажет и объяснит
    wallet.spend(60)                # ок
    print("Золото:", wallet.gold)   # 20
