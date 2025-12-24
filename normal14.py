def polynomial_inverse_mod(N: int) -> dict:
    """
    Находит обратный полином h(x) к f(x) в кольце F13[x]/(g(x)),
    то есть решает f(x)*h(x) ≡ 1 (mod g(x)).
    """

    p = 13  # поле F13

    # коэффициенты s0, s1, s2 для N=3
    s = [(i + N) % 11 for i in range(3)]   # s0, s1, s2
    f = [s[0], s[1], s[2]]                 # a0 + a1 x + a2 x²

    # g(x) по условию
    g = [2, 6, 0, 1, 1, 0, 0, 0, 1]        # степени 0..8

    # нормализация (убрать старшие нули)
    def norm(P):
        while len(P) > 1 and P[-1] == 0:
            P.pop()
        return P

    # сложение
    def add(a, b):
        m = max(len(a), len(b))
        res = [(0) for _ in range(m)]
        for i in range(m):
            res[i] = ((a[i] if i < len(a) else 0) +
                      (b[i] if i < len(b) else 0)) % p
        return norm(res)

    # вычитание
    def sub(a, b):
        m = max(len(a), len(b))
        res = [(0) for _ in range(m)]
        for i in range(m):
            res[i] = ((a[i] if i < len(a) else 0) -
                      (b[i] if i < len(b) else 0)) % p
        return norm(res)

    # умножение полиномов
    def mul(a, b):
        res = [0]*(len(a)+len(b)-1)
        for i in range(len(a)):
            for j in range(len(b)):
                res[i+j] = (res[i+j] + a[i]*b[j]) % p
        return norm(res)

    # умножение на константу
    def mulc(a, c):
        return norm([(x*c) % p for x in a])

    # обратный элемент в F13
    def inv(x):
        return pow(x, p-2, p)

    # деление с остатком
    def divmod_poly(a, b):
        a = a[:]
        b = norm(b[:])
        if len(b) == 1:
            inv_lead = inv(b[0])
            q = [ (x * inv_lead) % p for x in a ]
            return norm(q), [0]

        q = [0] * (len(a) - len(b) + 1)
        while len(a) >= len(b):
            lead = a[-1] * inv(b[-1]) % p
            shift = len(a) - len(b)
            q[shift] = lead
            subtr = [0]*shift + [(lead * x) % p for x in b]
            a = sub(a, subtr)

        return norm(q), norm(a)

    # расширенный евклид
    def egcd(a, b):
        u1, u2 = [1], [0]
        v1, v2 = [0], [1]
        while b != [0]:
            q, r = divmod_poly(a, b)
            a, b = b, r
            u1, u2 = u2, sub(u1, mul(q, u2))
            v1, v2 = v2, sub(v1, mul(q, v2))
        return a, u1, v1

    gcd_poly, u, v = egcd(f, g)

    # gcd должен быть 1 (иначе обратного нет)
    # обратный полином = u(x) mod g(x)
    h = norm(u)

    return {
        "f": f,
        "g": g,
        "gcd": gcd_poly,
        "inverse_h": h
    }
