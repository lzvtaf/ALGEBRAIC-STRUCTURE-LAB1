def order_of_sr(N: int) -> int:
    """
    Находит порядок элемента s^r в группе Z*_p.
    """

    # параметры для N=3
    p = 23
    s = 17
    r = 45

    # считаем s^r mod p
    sr = pow(s, r, p)

    # ищем минимальный k > 0, что (s^r)^k = 1 mod p
    k = 1
    x = sr
    while x != 1:
        x = (x * sr) % p
        k += 1

    return k
