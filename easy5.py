from typing import Dict

def prime_factorization(n: int) -> Dict[int, int]:
    """Разложение числа на простые множители."""
    factors = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            factors[d] = factors.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        factors[n] = factors.get(n, 0) + 1
    return factors

def factorial_plus_one_factors() -> Dict[int, Dict[int, int]]:
    """
    Возвращает словарь вида:
        { n: {простой_делитель: степень, ...}, ... }
    для n от 2 до 50, где ключ — n, значение — разложение n! + 1 на простые множители.
    """
    result = {}
    fact = 1
    for n in range(2, 51):
        fact *= n
        result[n] = prime_factorization(fact + 1)
    return result
