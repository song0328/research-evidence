#!/usr/bin/env python3
"""Check a neutral-2-opt / improving-3-opt escape on a nine-city instance.

Instance: symmetric integer distances, d[i][j] = randint(1, 10) drawn from
random.Random(3) in row-major upper-triangle order (i < j), n = 9.
Path: T0 -> T1 -> T2 with
  T0 = (0,4,5,8,1,2,3,6,7), T1 = (0,4,3,2,1,8,5,6,7), T2 = (0,1,2,3,8,5,6,7,4).
The script prints the costs, the number of replaced edges per step, and,
by enumerating all 20,160 tours, the cheapest tour at each replaced-edge
distance from T0. Standard library only. Usage: python -I check_mixed_escape.py
"""
import random
import sys
from itertools import permutations


def gen_instance(n, seed, lo, hi):
    rng = random.Random(seed)
    d = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            v = rng.randint(lo, hi)
            d[i][j] = d[j][i] = v
    return d


def edges(t):
    return {frozenset(e) for e in zip(t, t[1:] + t[:1])}


def main():
    n = 9
    d = gen_instance(n, 3, 1, 10)

    def cost(t):
        return sum(d[a][b] for a, b in zip(t, t[1:] + t[:1]))

    T0 = (0, 4, 5, 8, 1, 2, 3, 6, 7)
    T1 = (0, 4, 3, 2, 1, 8, 5, 6, 7)
    T2 = (0, 1, 2, 3, 8, 5, 6, 7, 4)
    costs = [cost(T0), cost(T1), cost(T2)]
    r01 = len(edges(T0) - edges(T1))
    r12 = len(edges(T1) - edges(T2))
    r02 = len(edges(T0) - edges(T2))
    print(f"costs {costs[0]} -> {costs[1]} -> {costs[2]}; replaced edges per step "
          f"{r01}, {r12}; T0 -> T2 directly: {r02}")
    assert costs == [31, 31, 30] and (r01, r12, r02) == (2, 3, 4)
    E0 = edges(T0)
    best = {}
    for p in permutations(range(1, n)):
        if p[0] > p[-1]:
            continue
        t = (0,) + p
        k = len(E0 - edges(t))
        c = cost(t)
        if k not in best or c < best[k]:
            best[k] = c
    print("cheapest tour by replaced edges from T0:",
          {k: best[k] for k in sorted(best)})
    assert best[2] == 31 and best[3] == 32 and best[4] == 30
    print("MIXED ESCAPE PATH OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
