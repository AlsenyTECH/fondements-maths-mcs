# -*- coding: utf-8 -*-
"""Vérifie par le calcul chaque énoncé et chaque nombre du nœud « arith-residus ».

    python3 outils/verifier_residus.py
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "code", "niveau1"))
from arith_residus import jacobi, legendre, paires  # noqa: E402

PREMIERS = [p for p in range(3, 200) if all(p % d for d in range(2, int(p ** .5) + 1))]


def carres(p):
    return {x * x % p for x in range(1, p)}


for p in PREMIERS:
    C = carres(p)
    assert len(C) == (p - 1) // 2
    L = {a: (0 if a == 0 else 1 if a in C else -1) for a in range(p)}
    assert all(legendre(a, p) == L[a] == jacobi(a, p) for a in range(p))
    assert sum(L.values()) == 0
    assert sum(L[x * (x + 1) % p] for x in range(p)) == -1
    assert L[p - 1] == (1 if p % 4 == 1 else -1)
    assert L[2 % p] == (1 if p % 8 in (1, 7) else -1)
    if p > 3:
        assert (L[3 % p] == 1) == (p % 12 in (1, 11))
        assert (L[-3 % p] == 1) == (p % 3 == 1)
    if p != 5:
        assert (L[5 % p] == 1) == (p % 5 in (1, 4))
    assert 4 * paires(p) == p - 4 - L[p - 1]
    assert (paires(p) >= 1) == (p >= 7)
    # nombre de solutions
    for a in range(p):
        assert sum(x * x % p == a for x in range(p)) == 1 + L[a]
        S = sum(L[(y * y + a) % p] for y in range(p))
        assert S == (p - 1 if a == 0 else -1)
        if a:
            assert sum((x * x - y * y - a) % p == 0 for x in range(p) for y in range(p)) == p - 1
    # preuve d'Eisenstein, étape par étape
    A = list(range(2, p, 2))
    for q in PREMIERS[:20]:
        if q == p:
            continue
        r = {a: q * a % p for a in A}
        assert sorted((-1) ** r[a] * r[a] % p for a in A) == A
        assert L[q % p] == (-1) ** sum(r.values()) == (-1) ** sum(q * a // p for a in A)
        s1 = sum(q * k // p for k in range(1, (p - 1) // 2 + 1))
        s2 = sum(p * k // q for k in range(1, (q - 1) // 2 + 1))
        assert L[q % p] == (-1) ** s1
        assert s1 + s2 == (p - 1) // 2 * ((q - 1) // 2)
    assert L[2 % p] == (-1) ** sum(2 * a // p for a in A)

# règles de Jacobi pour des entiers impairs quelconques
from math import gcd  # noqa: E402
def jacobi_def(a, n):
    r, d = 1, 3
    while n > 1:
        while n % d == 0:
            r, n = r * legendre(a, d), n // d
        d += 2
    return r
for m in range(3, 100, 2):
    assert jacobi_def(2, m) == (-1) ** ((m * m - 1) // 8)
    for n in range(3, 100, 2):
        assert jacobi(m, n) == jacobi_def(m, n)
        if gcd(m, n) == 1:
            assert jacobi_def(m, n) * jacobi_def(n, m) == (-1) ** ((m - 1) // 2 * ((n - 1) // 2))

# exemples chiffrés du cours
assert sorted(carres(13)) == [1, 3, 4, 9, 10, 12]
assert sorted(carres(11)) == [1, 3, 4, 5, 9]
assert 30 * 30 % 53 == 52 and legendre(30, 53) == -1
assert [legendre(a, 53) for a in (2, 3, 5)] == [-1, -1, -1]
assert legendre(2, 101) == -1 and legendre(7, 101) == -1 and legendre(14, 101) == 1
assert jacobi(2, 15) == 1 and all(x * x % 15 != 2 for x in range(15))
assert pow(5, 6, 23) == 8 and 8 * 8 % 23 == 18 and legendre(5, 23) == -1
assert legendre(13, 23) == 1 and pow(13, 6, 23) == 6 and 6 * 6 % 23 == 13
# Goldwasser-Micali, n = 77, y = 6
assert legendre(6, 7) == legendre(6, 11) == -1 and jacobi(6, 77) == 1
assert 6 * 4 % 77 == 24 and legendre(24, 7) == -1 and 9 % 7 == 2 and legendre(9, 7) == 1
assert legendre(24 * 9, 7) == -1 and 24 * 9 % 77 == 62
print("Tout est vérifié (%d nombres premiers)." % len(PREMIERS))
