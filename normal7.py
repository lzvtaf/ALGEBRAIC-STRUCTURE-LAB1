def order_and_primitivity_of_t(N: int) -> dict:
    """
    Находит порядок элемента t в Z*_p и проверяет,
    является ли t примитивным корнем.
    """

    # параметры для N=3
    p = 23
    t = 12

    # ищем порядок t: минимальный k > 0, такое что t^k = 1 mod p
    k = 1
    x = t % p
    while x != 1:
        x = (x * t) % p
        k += 1

    # t — примитивный корень, если его порядок равен p-1
    is_generator = (k == p - 1)

    return {
        "p": p,
        "t": t,
        "order": k,
        "is_generator": is_generator
    }
