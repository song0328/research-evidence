"""Construct and directly verify the 56 and 72 player schedules."""
from itertools import combinations

def times(a, b, p, modulus):
    # Elements have digits (constant, linear, ...) in base p.
    n = len(modulus)
    x = [(a // p**i) % p for i in range(n)]
    y = [(b // p**i) % p for i in range(n)]
    z = [0]*(2*n-1)
    for i, u in enumerate(x):
        for j, v in enumerate(y):
            z[i+j] += u*v
    for k in reversed(range(n, len(z))):
        for j, v in enumerate(modulus):
            z[k-n+j] -= z[k]*v
    return sum(z[i] % p * p**i for i in range(n))

def check(p, modulus):
    q = p**len(modulus)
    pairs = set()
    for slope in range(q):
        groups = [[] for _ in range(q)]
        for x in range(q-1):
            delta = times(x, slope, p, modulus)
            for y in range(q):
                key = sum(((y//k - delta//k) % p)*k for k in (p**i for i in range(len(modulus))))
                groups[key].append((x, y))
        for group in groups:
            if len(group) != q-1:
                raise ValueError(group)
            for pair in combinations(group, 2):
                if pair in pairs:
                    raise ValueError(pair)
                pairs.add(pair)
    print(q*(q-1), 'players', q, 'rounds', len(pairs), 'different pairs')

if __name__ == '__main__':
    check(2, [1, 1, 0])  # X^3 + X + 1
    check(3, [1, 0])     # X^2 + 1
