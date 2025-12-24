from itertools import permutations
import random

def solve_sigma_power_eq(N: int) -> dict:
    """
    Находит все перестановки σ в S_m, удовлетворяющие σ^n = (1 2 ... m−1).
    Возвращает количество решений и три случайных примера.
    """

    # параметры для N=3
    m = 4 + (N % 5)      # 7
    n = 2 + (N % 10)     # 5

    # симметрическая группа S_m
    G = list(permutations(range(m)))

    # правая часть уравнения: цикл (1 2 ... m-1)
    cycle = list(range(m))
    for i in range(m - 1):
        cycle[i] = i + 1
    cycle[m - 1] = 0
    target = tuple(cycle)

    # композиция
    def compose(p, q):
        return tuple(p[q[i]] for i in range(m))

    # степень σ^n
    def power(p, k):
        r = tuple(range(m))
        for _ in range(k):
            r = compose(r, p)
        return r

    # собираем все решения σ^n = target
    solutions = [g for g in G if power(g, n) == target]

    # три случайных решения (если меньше - берём все)
    examples = random.sample(solutions, min(3, len(solutions)))

    # что общего: все решения - корни степени n данного цикла
    common_feature = "Все решения - перестановки, которые при возведении в степень n дают цикл (1 2 ... m−1)."

    return {
        "m": m,
        "n": n,
        "target_cycle": target,
        "num_solutions": len(solutions),
        "examples": examples,
        "common_feature": common_feature
    }
