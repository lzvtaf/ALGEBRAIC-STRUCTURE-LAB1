from math import gcd

def subgroups_of_Zm_star(N: int) -> list:
    """
    Находит все подгруппы мультипликативной группы Z*_m.
    Возвращает их в виде списков элементов.
    """

    # параметры для N=3
    m = 4 + (N % 5)     # 7

    # сама группа Z*_m: все числа, взаимно простые с m
    G = [a for a in range(1, m) if gcd(a, m) == 1]

    # возведение в степень по mod m
    def power(a, k):
        r = 1
        for _ in range(k):
            r = (r * a) % m
        return r

    # подгруппа, порождённая элементом g
    def subgroup(g):
        H = {1, g}
        x = g
        while True:
            x = (x * g) % m
            if x == 1:
                break
            H.add(x)
        return frozenset(H)

    # собираем все подгруппы
    subs = []
    for g in G:
        H = subgroup(g)
        if H not in subs:
            subs.append(H)

    # возвращаем в удобном виде
    return [sorted(list(H)) for H in subs]
