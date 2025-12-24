import time
from typing import List

def gcd(a: int, b: int) -> int:
    """Вычисляет НОД (алгоритм Евклида)."""
    while b:
        a, b = b, a % b
    return a

def euler_phi_direct(n: int) -> int:
    """Вычисляет (n) прямым перебором."""
    count = 0
    for k in range(1, n + 1):
        if gcd(k, n) == 1:
            count += 1
    return count

def euler_phi_factor(n: int) -> int:
    """Вычисляет (n) через разложение на простые множители."""
    result = n
    p = 2
    while p * p <= n:
        if n % p == 0:
            while n % p == 0:
                n //= p
            result -= result // p
        p += 1
    if n > 1:
        result -= result // n
    return result

def compare_euler_phi_methods(test_values: List[int]) -> dict:
    """
    Сравнивает время работы трёх методов на заданных значениях.
    Возвращает словарь с тремя списками времён (в секундах).
    """
    results = {"direct": [], "factor": []}
    for val in test_values:
        start = time.time()
        euler_phi_direct(val)
        results["direct"].append(time.time() - start)

        start = time.time()
        euler_phi_factor(val)
        results["factor"].append(time.time() - start)
    return results
