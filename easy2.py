from typing import List, Tuple

def is_palindrome(n: int) -> bool:
    return str(n) == str(n)[::-1]

def is_prime(n: int) -> bool:
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

def palindromic_cubes_and_palindromic_primes() -> tuple[List[int], List[int]]:
    """
    Возвращает:
        tuple:
            - список всех палиндромов a < 100000, для которых a^3 — палиндром;
            - список всех простых p <= 10000, которые являются палиндромами.
    """
    pal_cubes = [a for a in range(1, 100000) if is_palindrome(a) and is_palindrome(a**3)]
    pal_primes = [p for p in range(2, 10001) if is_prime(p) and is_palindrome(p)]
    return pal_cubes, pal_primes
