# Единая формула цены со скидкой. Раньше была скопирована в двух местах.

from balance import DISCOUNT_PERCENT


def final_price(base):
    """Цена со скидкой. Размер скидки — один на всю игру (balance.py)."""
    return base - base * DISCOUNT_PERCENT // 100


if __name__ == "__main__":
    print("Цена 100 со скидкой:", final_price(100))
    print("Цена 250 со скидкой:", final_price(250))
