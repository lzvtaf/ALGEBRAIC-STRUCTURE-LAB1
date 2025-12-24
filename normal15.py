def generate_irreducible_polynomials(q: int, d: int) -> list:
    """
    Возвращает список всех неприводимых полиномов степени d над F_q.
    Полином представлен списком коэффициентов [a0, a1, ..., ad].
    """
    # нормализация — убрать ведущие нули
    def norm(P):
        while len(P) > 1 and P[-1] == 0:
            P.pop()
        return P

    # сложение
    def add(a, b):
        m = max(len(a), len(b))
        res = [0]*m
        for i in range(m):
            res[i] = ((a[i] if i < len(a) else 0) +
                      (b[i] if i < len(b) else 0)) % q
        return norm(res)

    # умножение полиномов
    def mul(a, b):
        res = [0] * (len(a) + len(b) - 1)
        for i in range(len(a)):
            for j in range(len(b)):
                res[i+j] = (res[i+j] + a[i]*b[j]) % q
        return norm(res)

    # деление с остатком
    def divmod_poly(a, b):
        a = a[:]
        b = norm(b[:])
        if len(b) == 1:
            inv_lead = pow(b[0], q-2, q)
            qpoly = [(x * inv_lead) % q for x in a]
            return norm(qpoly), [0]

        qpoly = [0] * (len(a) - len(b) + 1)
        while len(a) >= len(b):
            lead = a[-1] * pow(b[-1], q-2, q) % q
            shift = len(a) - len(b)
            qpoly[shift] = lead
            subtract = [0]*shift + [(lead*x) % q for x in b]
            a = add(a, [(-t) % q for t in subtract])
        return norm(qpoly), norm(a)

    # проверка делимости: a делится на b?
    def divisible(a, b):
        _, r = divmod_poly(a, b)
        return r == [0]

    # проверка приводимости
    def is_irreducible(poly):
        # 1) нет линейных корней
        for x in range(q):
            val = 0
            for i, c in enumerate(poly):
                val = (val + c * pow(x, i, q)) % q
            if val == 0:
                return False

        # 2) нет делителей степени 2..d//2
        for deg in range(1, d):
            if deg * 2 > d:
                break
            # перебор всех полиномов степени deg
            for coeffs in range(q**(deg+1)):
                # раскодируем число в полином
                P = []
                x = coeffs
                for _ in range(deg+1):
                    P.append(x % q)
                    x //= q
                if P[-1] == 0:   # должен быть старший член ≠ 0
                    continue
                if divisible(poly, P):
                    return False

        return True

    # генерируем все полиномы степени d

    irreducibles = []

    # полином представлен числами от 0 до q^(d+1)-1
    for mask in range(q**(d+1)):
        # декодируем mask → список коэффициентов
        P = []
        x = mask
        for _ in range(d+1):
            P.append(x % q)
            x //= q

        # старший коэффициент должен быть ненулевой
        if P[-1] == 0:
            continue

        if is_irreducible(P):
            irreducibles.append(P)

    return irreducibles
