def polynomial_roots_normal1(N: int) -> dict:
    """
    Находит корни двух полиномов в полях F4 и F7.
    """

    # коэффициенты зависят от N=3
    a = [(i + N) % 4 for i in range(9)]      # степени 0..8
    b = [(i + N) % 7 for i in range(7)]      # степени 0..6

    # f1(x) = x^9 + sum ai x^i  in F4[x]
    def f1(x):
        val = pow(x, 9, 4)
        for i in range(9):
            val = (val + a[i] * pow(x, i, 4)) % 4
        return val

    # f2(x) = sum bi x^i in F7[x]
    def f2(x):
        val = 0
        for i in range(7):
            val = (val + b[i] * pow(x, i, 7)) % 7
        return val

    # ищем корни простым перебором
    roots_f1 = [x for x in range(4) if f1(x) == 0]
    roots_f2 = [x for x in range(7) if f2(x) == 0]

    return {
        "coeffs_a": a,
        "coeffs_b": b,
        "roots_in_F4": roots_f1,
        "roots_in_F7": roots_f2
    }
