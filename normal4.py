def elements_of_order_k_in_cyclic_group(N: int) -> dict:
    """
    В циклической группе порядка m находит:
    • все элементы g, для которых g^k = e,
    • все элементы порядка k.
    """

    # параметры для N=3
    m = 4 + (N % 5)    # 7
    k = 1 + (N % 7)    # 4

    # элемент g в циклической группе Z_m - это просто число 0..m-1

    # g^k = e ⇔ k*g ≡ 0 (mod m)
    elements_gk_eq_e = [g for g in range(m) if (k * g) % m == 0]

    # порядок элемента g - это наименьшее t>0, такое что t*g ≡ 0 (mod m)
    def order(g):
        if g == 0:
            return 1    # нулевой элемент имеет порядок 1
        t = 1
        while (t * g) % m != 0:
            t += 1
        return t

    # элементы порядка k
    elements_order_k = [g for g in range(m) if order(g) == k]

    return {
        "m": m,
        "k": k,
        "elements_gk_eq_e": elements_gk_eq_e,
        "elements_order_k": elements_order_k
    }
