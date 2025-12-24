from typing import List, Tuple

def is_prime(n: int) -> bool:
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

def twin_primes_analysis(limit_pairs: int = 1000) -> Tuple[List[Tuple[int, int]], List[float]]:
    """
    Возвращает:
        - список первых`limit_pairs` пар близнецов (p, p+2);
        - список значений отношения pi_2(n) / pi(n) для n, соответствующих последним элементам каждой пары,
        →где pi_2(n) — количество пар близнецов <= n, pi(n) — количество простых <= n.
    """
    pairs, ratios = [], []
    primes = []
    twin_count = 0
    n = 2

    while len(pairs) < limit_pairs:
        if is_prime(n):
            primes.append(n)
            if len(primes) > 1 and primes[-1] - primes[-2] == 2:
                twin_count += 1
                pairs.append((primes[-2], primes[-1]))
                ratios.append(twin_count / len(primes))
        n += 1

    return pairs, ratios
