# Евклидов алгоритм для полиномов над F11

def poly_mod(p):
    return [x % 11 for x in p]

def poly_trim(p):
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p

def poly_add(a, b):
    n = max(len(a), len(b))
    res = [(0) for _ in range(n)]
    for i in range(n):
        res[i] = ((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % 11
    return poly_trim(res)

def poly_sub(a, b):
    n = max(len(a), len(b))
    res = [(0) for _ in range(n)]
    for i in range(n):
        res[i] = ((a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0)) % 11
    return poly_trim(res)

def poly_mul(a, b):
    res = [0] * (len(a) + len(b) - 1)
    for i in range(len(a)):
        for j in range(len(b)):
            res[i + j] = (res[i + j] + a[i] * b[j]) % 11
    return poly_trim(res)

def inv_mod11(a):
    for i in range(1, 11):
        if (a * i) % 11 == 1:
            return i
    raise ValueError("нет обратного элемента")

def poly_divmod(a, b):
    a = a[:]
    deg_a = len(a) - 1
    deg_b = len(b) - 1
    if deg_a < deg_b:
        return [0], a
    q = [0] * (deg_a - deg_b + 1)
    b_lead_inv = inv_mod11(b[-1])
    while len(a) >= len(b):
        coef = (a[-1] * b_lead_inv) % 11
        shift = len(a) - len(b)
        q[shift] = coef
        for i in range(len(b)):
            a[shift + i - len(b)] = (a[shift + i - len(b)] - coef * b[i]) % 11
        poly_trim(a)
    return poly_trim(q), poly_trim(a)

def poly_gcd_extended(a, b):
    # расширенный евклидов алгоритм для полиномов
    u0, u1 = [1], [0]
    v0, v1 = [0], [1]
    while b != [0]:
        q, r = poly_divmod(a, b)
        a, b = b, r
        u0, u1 = u1, poly_sub(u0, poly_mul(q, u1))
        v0, v1 = v1, poly_sub(v0, poly_mul(q, v1))
    lead_inv = inv_mod11(a[-1])
    gcd = [(x * lead_inv) % 11 for x in a]
    u = [(x * lead_inv) % 11 for x in u0]
    v = [(x * lead_inv) % 11 for x in v0]
    return gcd, u, v



