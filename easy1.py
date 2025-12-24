from typing import List, Tuple

def _is_palindrome(n: int) -> bool:
    s = str(n)
    return s == s[::-1]

def _rotations(s: str) -> List[str]:
    return [s[i:] + s[:i] for i in range(len(s))]

def _sieve(limit: int) -> set[int]:
    is_prime = [False, False] + [True] * (limit - 2)
    for p in range(2, int(limit ** 0.5) + 1):
        if is_prime[p]:
            for multiple in range(p * p, limit, p):
                is_prime[multiple] = False
    return {i for i, prime in enumerate(is_prime) if prime}

def palindromic_squares_and_circular_primes() -> Tuple[List[int], List[int]]:
    """
    Возвращает:
        tuple:
            - список всех палиндромов a < 100000, для которых a^2 — палиндром;
            - список всех простых p < 1000000, все циклические перестановки цифр которых также просты.
    """
    pals = [a for a in range(1, 100000) if _is_palindrome(a) and _is_palindrome(a * a)]

    primes = _sieve(10**6)
    circular = []
    allowed_digits = {"1", "3", "7", "9"}

    for p in primes:
        s = str(p)
        if len(s) > 1 and any(d not in allowed_digits for d in s):
            continue
        if all(int(rot) in primes for rot in _rotations(s)):
            circular.append(p)

    return pals, circular
