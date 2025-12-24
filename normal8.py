from math import gcd

def generators_of_Zm_star(N: int) -> list:
    """
    Возвращает все примитивные корни (образующие)
    мультипликативной группы Z*_m.
    """

    # параметры для N=3
    m = 4 + (N % 5)   # 7

    # сама группа Z*_m
    G = [a for a in range(1, m) if gcd(a, m) == 1]
    group_order = len(G)     # для m=7 → 6

    # порядок элемента
    def order(a):
        x = a % m
        k = 1
        while x != 1:
            x = (x * a) % m
            k += 1
        return k

    # образующий - элемент максимального порядка
    generators = [a for a in G if order(a) == group_order]

    return generators
