from itertools import permutations

def subgroups_of_Sm(N: int) -> dict:
    """
    Строит подгруппы симметрической группы S_m.
    Возвращает выбранную подгруппу, её индекс,
    смежные классы и признак нормальности.
    """

    # m = 4 + (N mod 5); при N=3 → m=7
    m = 4 + (N % 5)

    # симметрическая группа S_m
    G = list(permutations(range(m)))

    # композиция двух перестановок
    def compose(p, q):
        return tuple(p[q[i]] for i in range(m))

    # инверсия перестановки
    def invert(p):
        inv = [0]*m
        for i, pi in enumerate(p):
            inv[pi] = i
        return tuple(inv)

    # циклическая подгруппа, порождённая g
    def cyclic_subgroup(g):
        H = {g}
        changed = True
        while changed:
            changed = False
            for a in list(H):
                for b in list(H):
                    c = compose(a, b)
                    if c not in H:
                        H.add(c)
                        changed = True
        return frozenset(H)

    # собираем все подгруппы
    subgroups = []
    for g in G:
        H = cyclic_subgroup(g)
        if H not in subgroups:
            subgroups.append(H)

    # выбираем подгруппу по правилу
    idx = N % len(subgroups)
    H = subgroups[idx]

    # левые смежные классы
    left = []
    seen = set()
    for g in G:
        coset = frozenset(compose(g, h) for h in H)
        if coset not in seen:
            seen.add(coset)
            left.append(coset)

    # правые смежные классы
    right = []
    seen = set()
    for g in G:
        coset = frozenset(compose(h, g) for h in H)
        if coset not in seen:
            seen.add(coset)
            right.append(coset)

    # проверка нормальности
    def is_normal(H):
        for g in G:
            inv_g = invert(g)
            for h in H:
                if compose(compose(g, h), inv_g) not in H:
                    return False
        return True

    return {
        "m": m,
        "num_subgroups": len(subgroups),
        "chosen_index": idx,
        "subgroup": H,
        "index": len(G) // len(H),
        "is_normal": is_normal(H),
        "left_cosets": left,
        "right_cosets": right
    }
