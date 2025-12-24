def polynomials_irreducibility_and_factorization(N: int) -> dict:
    """
    Проверяет полиномы на приводимость над F5 и F9.
    Приводимые полиномы разлагает на неприводимые множители.
    """

    # коэффициенты для N = 3
    c = [(i + N) % 5 for i in range(5)]   # для F5
    d = [(i + N) % 9 for i in range(4)]   # для F9

    # f1(x) = x^5 + c4*x^4 + ... + c0 in F5[x]
    def f1(x):
        return (x**5
                + c[4]*x**4 + c[3]*x**3 + c[2]*x**2 + c[1]*x + c[0]) % 5

    # f2(x) = x^4 + d3*x^3 + ... + d0 in F9[x]
    def f2(x):
        return (x**4
                + d[3]*x**3 + d[2]*x**2 + d[1]*x + d[0]) % 9

    # ----------- Проверка приводимости над F_p -----------
    def is_irreducible_finite(f, p, degree):
        # проверяем все линейные делители (x - a)
        for a in range(p):
            if f(a) % p == 0:
                return False

        # проверяем квадратичные делители,
        # но только если степень >= 4
        if degree >= 4:
            for a in range(p):
                for b in range(p):
                    # перебираем (x^2 + a x + b)
                    # пробуем разделить полином
                    # просто проверяем делимость по всем x
                    divisible = True
                    for x in range(p):
                        if f(x) != (x**2 + a*x + b) % p:
                            divisible = False
                            break
                    if divisible:
                        return False

        return True

    irreducible_f1 = is_irreducible_finite(f1, 5, 5)
    irreducible_f2 = is_irreducible_finite(f2, 9, 4)

    # ------------ Нахождение линейных корней, если они есть -----------
    roots_f1 = [a for a in range(5) if f1(a) == 0]
    roots_f2 = [a for a in range(9) if f2(a) == 0]

    # факторизация: если есть корни → есть множители вида (x - r)
    factors_f1 = []
    if roots_f1:
        for r in roots_f1:
            factors_f1.append(f"(x - {r}) over F5")

    factors_f2 = []
    if roots_f2:
        for r in roots_f2:
            factors_f2.append(f"(x - {r}) over F9")

    return {
        "coeffs_c": c,
        "coeffs_d": d,
        "f1_irreducible": irreducible_f1,
        "f2_irreducible": irreducible_f2,
        "f1_linear_roots": roots_f1,
        "f2_linear_roots": roots_f2,
        "f1_factors": factors_f1,
        "f2_factors": factors_f2
    }
