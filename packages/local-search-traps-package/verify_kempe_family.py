#!/usr/bin/env python3
"""Build and check the explicit (2k+2)-vertex plateau openers, k = 3..15.

Construction (s = k - 3, colours 0 = A, 1 = B, 2 = C, 3.. = extra):
  base     vertices 0,1 colour A; 2,3,4 colour B; 5,6,7 colour C; edges
           01 02 03 06 07 12 14 15 16 25 35 46 47            (13 edges)
  extra    for t = 0..s-1 two vertices x_t = 8+2t, y_t = 9+2t of colour 3+t,
           joined to
             A:  0x_t 0y_t 1x_t 1y_t                            (4 edges)
             B:  2x_t 3y_t 4x_t                                 (3 edges)
             C:  5x_t 6y_t 7x_t                                 (3 edges)
           and for t < t':  x_t x_t'  and  y_t y_t'             (2 edges)
Total edges 13 + 10 s + s (s - 1); vertices 2k + 2.

For every k the script checks, by enumerating all single moves:
  start cost 1; every one of the n(k-1) single recolourings raises the
  cost (minimum resulting cost 2); {2,3,5} is a connected component of the
  subgraph induced by colours 1 and 2; swapping 1 <-> 2 on it keeps the
  monochromatic edge set; afterwards recolouring vertex 0 to colour 1
  gives cost 0; vertex and edge counts match the formulas.
Standard library only. Usage: python -I verify_kempe_family.py [kmax]
"""
import sys


def build(k):
    s = k - 3
    col = [0, 0, 1, 1, 1, 2, 2, 2]
    E = {(0, 1), (0, 2), (0, 3), (0, 6), (0, 7), (1, 2), (1, 4), (1, 5),
         (1, 6), (2, 5), (3, 5), (4, 6), (4, 7)}
    xs = []
    for t in range(s):
        x, y = 8 + 2 * t, 9 + 2 * t
        col += [3 + t, 3 + t]
        xs.append((x, y))
        for a, b in [(0, x), (0, y), (1, x), (1, y), (2, x), (3, y), (4, x),
                     (5, x), (6, y), (7, x)]:
            E.add((a, b))
    for t in range(s):
        for t2 in range(t + 1, s):
            E.add((xs[t][0], xs[t2][0]))
            E.add((xs[t][1], xs[t2][1]))
    return col, sorted(E)


def check(k):
    col, E = build(k)
    n = len(col)
    s = k - 3
    nbr = [set() for _ in range(n)]
    for a, b in E:
        assert a != b
        nbr[a].add(b)
        nbr[b].add(a)

    def cnt(v, c, X):
        return sum(1 for w in nbr[v] if c[w] == X)

    def cost(c):
        return sum(1 for a, b in E if c[a] == c[b])

    c0 = cost(col)
    deltas = [cnt(v, col, X) - cnt(v, col, col[v])
              for v in range(n) for X in range(k) if X != col[v]]
    # brute-force the moves as well, not only the delta formula
    brute = []
    for v in range(n):
        for X in range(k):
            if X != col[v]:
                c = list(col)
                c[v] = X
                brute.append(cost(c) - c0)
    assert deltas == brute
    assert len(brute) == n * (k - 1)
    assert min(brute) >= 1, "not strict"
    # Kempe component of vertex 2 in colours {1,2}
    comp, stack = {2}, [2]
    while stack:
        w = stack.pop()
        for x in nbr[w]:
            if x not in comp and col[x] in (1, 2):
                comp.add(x)
                stack.append(x)
    assert comp == {2, 3, 5}, comp
    c1 = [(3 - col[v]) if v in comp else col[v] for v in range(n)]
    assert {e for e in E if col[e[0]] == col[e[1]]} == {e for e in E if c1[e[0]] == c1[e[1]]}
    c2 = list(c1)
    c2[0] = 1
    res = (c0, c0 + min(brute), cost(c1), cost(c2))
    assert res == (1, 2, 1, 0), res
    assert n == 2 * k + 2
    assert len(E) == 13 + 10 * s + s * (s - 1), (len(E), s)
    sizes = [col.count(X) for X in range(k)]
    return n, len(E), sizes, res, len(brute)


def main():
    kmax = int(sys.argv[1]) if len(sys.argv) > 1 else 15
    for k in range(3, kmax + 1):
        n, m, sizes, res, moves = check(k)
        print(f"k={k:2d} n={n:2d} edges={m:3d} class sizes={sizes} "
              f"single moves={moves:3d} costs={res[0]}/{res[1]}/{res[2]}/{res[3]}")
    print(f"KEMPE FAMILY OK for k=3..{kmax}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
