def cyclic_subgroup_in_Zm_additive(N: int) -> dict:
    """
    Находит циклическую подгруппу в Z_m, порождённую t,
    её порядок и все порождающие элементы.
    """

    # параметры для N=3
    m = 4 + (N % 5)      # 7
    t = 12 % m           # t mod m = 5

    # строим подгруппу <t>
    H = []
    x = 0
    seen = set()
    while x not in seen:
        seen.add(x)
        H.append(x)
        x = (x + t) % m

    # подгруппа как множество
    Hset = set(H)

    # порядок подгруппы
    order = len(H)

    # порождающие элементы:
    # g является порождающим, если <g> = <t>
    def subgroup(g):
        S = []
        y = 0
        seen_g = set()
        while y not in seen_g:
            seen_g.add(y)
            S.append(y)
            y = (y + g) % m
        return set(S)

    generators = [g for g in range(m) if subgroup(g) == Hset]

    # связь с t: все генераторы — это элементы, когратно связанные с t.
    relation = "Все порождающие элементы дают ту же подгруппу, что и t."

    return {
        "m": m,
        "t": t,
        "subgroup": sorted(Hset),
        "order": order,
        "generators": generators,
        "relation": relation
    }
