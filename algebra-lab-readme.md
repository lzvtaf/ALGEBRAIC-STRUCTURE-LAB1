# Algebraic Structures — Lab 1

Solutions to the first lab of the Algebraic Structures course, Faculty of AI Technologies, ITMO University (2025).
21 problems in Python: 6 at *easy* level (number theory) and 15 at *normal* level (group theory and finite fields).

## Easy level — number theory

- Palindromes `a < 10⁵` whose square and cube are also palindromes
- Circular primes: primes `p < 10⁶` where every cyclic digit rotation stays prime
- Palindromic primes up to 10 000
- Primes built from two digits only ({1,3}, {1,5}, {1,7}, {1,9}) — first 100 of each, with analysis of which type is rarest and why
- Twin primes: first 1000 pairs `(p, p+2)`, and how the ratio `π₂(n)/π(n)` behaves as `n` grows
- Factorization of `n! + 1` for `n = 2..50` — largest number of distinct prime divisors, and cases with a prime factor above 10⁶
- Euler's totient `φ(n)` implemented two ways — direct `gcd` enumeration and via prime factorization — with a runtime comparison against `sympy.euler_phi`

## Normal level — groups and fields

Symmetric groups, subgroups and cosets, element order, cyclic subgroups and generators, group isomorphism, finite fields, polynomial roots, irreducibility, factorization into irreducible polynomials, extended Euclidean algorithm.

## Structure

Files are named after the problem set: `easy1..6.py`, `normal1..15.py`.
Each file is self-contained and runnable on its own.

```bash
python easy1.py
```

**Stack:** Python, SymPy
