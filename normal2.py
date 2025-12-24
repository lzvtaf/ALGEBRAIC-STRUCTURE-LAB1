from itertools import permutations

def element_powers_in_Sm(N: int) -> dict:
    """
    Берёт элемент g из S_m по индексу (N mod |S_m|).
    Возвращает порядки g^n1, g^n2, g^n3 и порядки
    циклических подгрупп, которые они порождают.
    """

    # параметры для N=3
    m = 4 + (N % 5)      # m = 7
    n1 = N % 6           # 3
    n2 = (N + 1) % 6     # 4
    n3 = (N + 2) % 6     # 5

    # S_m
    G = list(permutations(range(m)))
    size = len(G)

    # выбираем элемент g по индексу
    g = G[N % size]

    # композиция перестановок
    def compose(p, q):
        return tuple(p[q[i]] for i in range(m))

    # степень перестановки
    def power(p, k):
        r = tuple(range(m))
        for _ in range(k):
            r = compose(r, p)
        return r

    # порядок перестановки
    def order(p):
        cur = tuple(range(m))
        k = 1
        cur = compose(cur, p)
        while cur != tuple(range(m)):
            cur = compose(cur, p)
            k += 1
        return k

    # порядок циклической подгруппы совпадает с order(g)
    def cyclic_order(p):
        return order(p)

    # степени
    g1 = power(g, n1)
    g2 = power(g, n2)
    g3 = power(g, n3)

    return {
        "m": m,
        "g": g,
        "n1": n1,
        "n2": n2,
        "n3": n3,
        "order_g_n1": order(g1),
        "order_g_n2": order(g2),
        "order_g_n3": order(g3),
        "cyclic_order_g_n1": cyclic_order(g1),
        "cyclic_order_g_n2": cyclic_order(g2),
        "cyclic_order_g_n3": cyclic_order(g3)
    }
