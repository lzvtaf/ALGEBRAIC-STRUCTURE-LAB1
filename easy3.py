from typing import Dict, List

def is_prime(n: int) -> bool:
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

def primes_with_two_digits() -> Dict[str, List[int]]:
    """Возвращает словарь вида:
        {
            '13': [первые 100 простых из {1,3}],
            '15': [первые 100 простых из {1,5}],
            '17': [первые 100 простых из {1,7}],
            '19': [первые 100 простых из {1,9}]
        }
    """
    result = {}
    for pair in ['13', '15', '17', '19']:
        digits = set(pair)
        primes = []
        n = 2
        while len(primes) < 100:
            if is_prime(n) and set(str(n)) <= digits:
                primes.append(n)
            n += 1
        result[pair] = primes
    return result
