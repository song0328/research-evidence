#!/usr/bin/env python3
"""Census of strict k-opt local optima in 300 random eight-city metric instances.

Standard-library re-implementation of an earlier NumPy census (same
instance generators and seeds). Two families, 150 instances each:
  (E) Euclidean: 8 points uniform in [0,1]^2 from random.Random(10000+seed),
      Euclidean distances as floats;
  (M) integer metric: each off-diagonal distance randint(1,11)+9 drawn
      from random.Random(20000+seed) in row-major upper-triangle order
      (all distances in 10..20, hence metric).
A tour t that is NOT globally optimal is counted as a
strict k-opt local optimum if every tour s with 2 <= |t \\ s| <= k is
strictly longer. Tour lengths are summed in tour order, as in the original.
Counts are reported per k = 2..5: number of instances with at least one
such tour, and the total number of such tours.

Usage: python -I census_tsp_metric.py     (a few seconds)
"""
import random
import sys
import time
from itertools import permutations

N = 8


def all_tours(n):
    for p in permutations(range(1, n)):
        if p[0] > p[-1]:
            continue
        yield (0,) + p


def tour_len(t, d):
    n = len(t)
    return sum(d[t[i]][t[(i + 1) % n]] for i in range(n))


def gen_euclidean(seed):
    rng = random.Random(10000 + seed)
    pts = [(rng.random(), rng.random()) for _ in range(N)]
    d = [[0.0] * N for _ in range(N)]
    for i in range(N):
        for j in range(i + 1, N):
            v = ((pts[i][0] - pts[j][0]) ** 2 + (pts[i][1] - pts[j][1]) ** 2) ** 0.5
            d[i][j] = d[j][i] = v
    return d


def gen_int_metric(seed):
    rng = random.Random(20000 + seed)
    d = [[0] * N for _ in range(N)]
    for i in range(N):
        for j in range(i + 1, N):
            v = rng.randint(1, 11) + 9
            d[i][j] = d[j][i] = v
    return d


def edge_mask(t):
    m = 0
    for i in range(N):
        a, b = t[i], t[(i + 1) % N]
        if a > b:
            a, b = b, a
        m |= 1 << (a * N + b)
    return m


def main():
    t0 = time.time()
    tours = list(all_tours(N))
    masks = [edge_mask(t) for t in tours]
    T = len(tours)
    # neighbours with 2..5 replaced edges, grouped by replaced count
    nbrs = [[[] for _ in range(6)] for _ in range(T)]
    row0 = [0] * (N + 1)
    for i in range(T):
        mi = masks[i]
        for j in range(T):
            k = bin(mi & ~masks[j]).count("1")
            if i == 0:
                row0[k] += 1
            if 2 <= k <= 5:
                nbrs[i][k].append(j)
    print("replaced-edge histogram from tour 0:", row0, flush=True)
    assert row0 == [1, 0, 20, 96, 302, 640, 740, 544, 177]
    out = {"n": N, "instances_per_family": 150, "row0_histogram": row0}
    for name, gen in (("euclidean", gen_euclidean), ("int_metric", gen_int_metric)):
        agg = {"with_strict": {str(k): 0 for k in range(2, 6)},
               "total_strict": {str(k): 0 for k in range(2, 6)},
               "n_global_min_tours": 0, "examples_4opt": [],
               "max_triangle_violation": 0.0}
        for s in range(150):
            d = gen(s)
            agg["max_triangle_violation"] = max(
                agg["max_triangle_violation"],
                max(d[i][j] - d[i][m] - d[m][j] for i in range(N)
                    for j in range(N) for m in range(N)))
            costs = [tour_len(t, d) for t in tours]
            g = min(costs)
            agg["n_global_min_tours"] += costs.count(g)
            hit = {k: 0 for k in range(2, 6)}
            for i in range(T):
                c = costs[i]
                if c == g:
                    continue
                for k in range(2, 6):
                    if any(costs[j] <= c for j in nbrs[i][k]):
                        break
                    hit[k] += 1  # strict for every K <= k reached so far
                    if k == 4:
                        best = min(costs[j] for kk in (2, 3, 4) for j in nbrs[i][kk])
                        agg["examples_4opt"].append(
                            {"seed": s, "tour": list(tours[i]), "length": c,
                             "gap": c - g, "best_within_4": best})
            for k in range(2, 6):
                agg["total_strict"][str(k)] += hit[k]
                if hit[k]:
                    agg["with_strict"][str(k)] += 1
        print(f"{name}: instances with a strict k-opt optimum above the optimum "
              f"{agg['with_strict']}; total such tours {agg['total_strict']}; "
              f"optimal tours per instance {agg['n_global_min_tours'] / 150:.2f}; "
              f"max triangle excess {agg['max_triangle_violation']:.3g}", flush=True)
        for ex in agg["examples_4opt"]:
            print(f"  4-opt example: {ex}")
        out[name] = agg
    expected = {"euclidean": ({"2": 62, "3": 4, "4": 1, "5": 0}, {"2": 88, "3": 4, "4": 1, "5": 0}),
                "int_metric": ({"2": 88, "3": 3, "4": 0, "5": 0}, {"2": 156, "3": 3, "4": 0, "5": 0})}
    for name, (w, tot) in expected.items():
        assert out[name]["with_strict"] == w, (name, out[name]["with_strict"])
        assert out[name]["total_strict"] == tot, (name, out[name]["total_strict"])
    print(f"CENSUS MATCHES PREVIOUS RUN ({time.time() - t0:.0f} s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
