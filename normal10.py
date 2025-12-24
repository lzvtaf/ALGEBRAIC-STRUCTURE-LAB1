from math import gcd

def isomorphism_of_cyclic_subgroup_Zm_star(N: int) -> dict:
    """
    Строит циклическую подгруппу в Z*_m, порождённую t,
    и указывает, какой циклической подгруппе в S_d она изоморфна.
    """

    # параметры для N=3
    m = 4 + (N % 5)      # 7
    t = 12 % m           # 5

    # сама группа Z*_m
    G = [a for a in range(1, m) if gcd(a, m) == 1]

    # строим <t>
    H = []
    x = 1
    seen = set()
    while x not in seen:
        seen.add(x)
        H.append(x)
        x = (x * t) % m

    d = len(H)  # порядок подгруппы

    # в S_d изоморфная подгруппа — это <(1 2 ... d)>
    iso_subgroup = f"⟨(1 2 3 ... {d})⟩ в S_{d}"

    return {
        "m": m,
        "t": t,
        "subgroup": H,
        "order": d,
        "isomorphic_to": iso_subgroup
    }
