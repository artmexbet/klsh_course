# ЗАДАНИЕ. Сделай Покедекс синглтоном — единственным на всю игру.


class Pokedex:
    _instance = None

    def __new__(cls):
        # TODO: если cls._instance ещё None — создай его через super().__new__(cls)
        #       и заведи у него пустой список seen
        # TODO: верни cls._instance
        pass

    def register(self, species):
        # TODO: добавь species в self.seen (если его там ещё нет) и напечатай
        pass


# --- Проверка ---
if __name__ == "__main__":
    a = Pokedex()
    b = Pokedex()
    print("Один и тот же объект?", a is b)   # должно быть True
    a.register("Огнелис")
    b.register("Водоплюх")
    print("seen:", a.seen)                   # должны быть оба вида
