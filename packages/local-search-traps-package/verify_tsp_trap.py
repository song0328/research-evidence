#!/usr/bin/env python3
"""Check the eight-city metric 4-opt trap in data/tsp8_trap.json.

A tour is identified with its set of 8 undirected edges. The k-opt
neighbourhood of a tour A is the set of tours T != A with |A \\ T| <= k
(equivalently |A xor T| <= 2k), i.e. T is reached by deleting at most k
edges of A and adding the same number of edges.

Checks:
  1. the matrix is symmetric, integer, zero on the diagonal, positive off
     it, and satisfies all 8*8*8 triangle inequalities;
  2. enumeration of all (8-1)!/2 = 2520 tours (city 0 first, second city
     smaller than last city) gives 2520 distinct edge sets;
  3. the histogram of |A \\ T| with count and minimum cost per class equals
     the expected table; in particular the minimum over 2, 3, 4 replaced
     edges is 90 > 88 = cost(A), and the global minimum 86 is reached at 5;
  4. over all 2520 tours: the strict k-opt local optima (k = 2..5) that are
     not globally optimal, by an all-pairs comparison.
Standard library only, integers only. Usage: python -I verify_tsp_trap.py
"""
import json
import os
import sys
from itertools import permutations


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "data", "tsp8_trap.json")
    with open(path, encoding="utf-8") as f:
        W = json.load(f)
    n = W["n"]
    D = W["distance"]
    # 1. metric
    assert len(D) == n and all(len(r) == n for r in D)
    assert all(isinstance(x, int) for r in D for x in r)
    assert all(D[i][i] == 0 for i in range(n))
    assert all(D[i][j] == D[j][i] > 0 for i in range(n) for j in range(n) if i != j)
    viol = sum(1 for i in range(n) for j in range(n) for m in range(n)
               if D[i][j] > D[i][m] + D[m][j])
    off = [D[i][j] for i in range(n) for j in range(n) if i != j]
    print(f"metric: 512 triangle inequalities checked, violations {viol}; "
          f"off-diagonal range {min(off)}..{max(off)}")
    assert viol == 0

    eid = {}
    for i in range(n):
        for j in range(i + 1, n):
            eid[(i, j)] = len(eid)

    def mask(t):
        m = 0
        for a, b in zip(t, t[1:] + t[:1]):
            m |= 1 << eid[(min(a, b), max(a, b))]
        return m

    w = [0] * len(eid)
    for (i, j), e in eid.items():
        w[e] = D[i][j]

    def cost_mask(m):
        return sum(w[e] for e in range(len(w)) if m >> e & 1)

    # 2. enumeration
    tours = [(0,) + p for p in permutations(range(1, n)) if p[0] < p[-1]]
    masks = [mask(t) for t in tours]
    assert len(tours) == 2520 and len(set(masks)) == 2520
    costs = [cost_mask(m) for m in masks]
    # direct tour-order cost as a second computation
    for t, c in zip(tours, costs):
        assert c == sum(D[a][b] for a, b in zip(t, t[1:] + t[:1]))
    gmin = min(costs)

    A = tuple(W["trap_tour"])
    B = tuple(W["optimal_tour_example"])
    mA, mB = mask(A), mask(B)
    cA = cost_mask(mA)
    hist = {}
    for m, c in zip(masks, costs):
        k = bin(m & ~mA).count("1")  # edges of A replaced = |T \ A| = |A \ T|
        assert k == bin(mA & ~m).count("1")
        cnt, lo = hist.get(k, (0, None))
        hist[k] = (cnt + 1, c if lo is None else min(lo, c))
    print(f"tours enumerated: {len(tours)}; cost(A) = {cA}; global minimum = {gmin}; "
          f"tours at the minimum: {costs.count(gmin)}")
    print("replaced edges k | tours | cheapest")
    for k in sorted(hist):
        print(f"  {k} | {hist[k][0]:4d} | {hist[k][1]}")
    kB = bin(mA & ~mB).count("1")
    print(f"example optimal tour {list(B)}: cost {cost_mask(mB)}, replaces {kB} edges of A")
    opt_k = sorted({bin(mA & ~m).count('1') for m, c in zip(masks, costs) if c == gmin})
    print(f"replaced-edge counts of all optimal tours: {opt_k}")
    exp = W["expected"]
    assert len(tours) == exp["tours"] and cA == exp["trap_cost"] and gmin == exp["optimum"]
    assert {str(k): list(v) for k, v in hist.items()} == exp["histogram_by_replaced_edges"]
    assert cost_mask(mB) == gmin
    neutral_or_better = sum(1 for m, c in zip(masks, costs)
                            if 2 <= bin(mA & ~m).count("1") <= 4 and c <= cA)
    print(f"tours within 2..4 replaced edges with cost <= {cA}: {neutral_or_better}")
    assert neutral_or_better == 0

    # 4. strict k-opt local optima over all tours
    T = len(masks)
    best = [[None] * 6 for _ in range(T)]  # best[i][k] = min cost at exactly k replaced
    for i in range(T):
        mi = masks[i]
        row = best[i]
        for j in range(T):
            if i == j:
                continue
            k = bin(mi & ~masks[j]).count("1")
            if k <= 5:
                c = costs[j]
                if row[k] is None or c < row[k]:
                    row[k] = c
    summary = {}
    for K in range(2, 6):
        trapped = []
        for i in range(T):
            nb = min(x for x in best[i][2:K + 1] if x is not None)
            if costs[i] > gmin and nb > costs[i]:
                trapped.append(i)
        summary[K] = [list(tours[i]) + [costs[i]] for i in trapped]
        print(f"strict {K}-opt local optima above the optimum: {len(trapped)}"
              + (f" e.g. {[list(tours[i]) for i in trapped[:3]]}" if trapped else ""))
    assert summary[4] == [list(A) + [cA]]
    assert summary[5] == []
    print("TSP TRAP OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
