#!/usr/bin/env python3
"""Exhaustive search for Kempe plateau openers on small graphs.

A configuration is a simple graph G on vertices 0..n-1 together with a
(not necessarily proper) colouring c: V -> {0..k-1}. The cost is the
number of monochromatic edges. c is a strict local optimum if every
single-vertex recolouring strictly increases the cost. c is a plateau
opener if it is a strict local optimum and some Kempe swap (exchange of
two colours X, Y on one connected component of the subgraph induced by
the vertices coloured X or Y) yields a colouring that admits a strictly
improving single-vertex recolouring.

Completeness of the enumeration. Both properties are invariant under
relabelling vertices and under permuting colour names. Every pair (G, c)
is therefore equivalent to one in which the colour classes are the
consecutive vertex intervals [0, s_0), [s_0, s_0 + s_1), ... with
s_0 >= s_1 >= ... >= s_{k-1} >= 0. For each such size vector the script
enumerates EVERY labelled graph on n vertices whose vertices all satisfy
the strictness inequality (no further symmetry is broken, so many
isomorphic copies are visited; this costs time, not correctness).

Strictness is local: vertex v is strict iff its neighbourhood N(v)
satisfies |N(v) & class X| > |N(v) & class c(v)| for all X != c(v). The
search fixes N(0), N(1), ... in turn; N(v) is drawn from the strict
neighbourhoods of v that agree with the edges already fixed to earlier
vertices. Graphs with more than --max-edges edges are pruned when the
option is given.

Standard library only. Usage:
    python -I search_kempe_minimality.py --k 3 --n 8
    python -I search_kempe_minimality.py --k 3 --n 9 --max-edges 12
"""
import argparse
import json
import sys
import time


def size_vectors(n, k):
    """Non-increasing k-tuples of non-negative integers summing to n."""
    def rec(rem, parts, cap):
        if parts == 0:
            if rem == 0:
                yield ()
            return
        for s in range(min(rem, cap), -1, -1):
            for tail in rec(rem - s, parts - 1, s):
                yield (s,) + tail
    yield from rec(n, k, n)


def popcount(x):
    return bin(x).count("1")


def strict_neighbourhoods(n, col, cls, v):
    """All masks N (bit v clear) that make vertex v strict."""
    k = len(cls)
    own = cls[col[v]]
    out = []
    full = (1 << n) - 1
    for N in range(1 << n):
        if N >> v & 1:
            continue
        m = popcount(N & own)
        if all(popcount(N & cls[X]) > m for X in range(k) if X != col[v]):
            out.append(N)
    return out


def single_move_deltas_min(adj, col, k, n):
    """Minimum cost change over all single-vertex recolourings."""
    best = None
    for v in range(n):
        cnt = [0] * k
        a = adj[v]
        while a:
            low = a & -a
            cnt[col[low.bit_length() - 1]] += 1
            a ^= low
        own = cnt[col[v]]
        for X in range(k):
            if X != col[v]:
                d = cnt[X] - own
                if best is None or d < best:
                    best = d
    return best


def kempe_components(adj, col, X, Y, n):
    seen = 0
    comps = []
    for v in range(n):
        if col[v] not in (X, Y) or seen >> v & 1:
            continue
        comp = 0
        stack = [v]
        seen |= 1 << v
        while stack:
            w = stack.pop()
            comp |= 1 << w
            a = adj[w]
            while a:
                low = a & -a
                x = low.bit_length() - 1
                a ^= low
                if not seen >> x & 1 and col[x] in (X, Y):
                    seen |= 1 << x
                    stack.append(x)
        comps.append(comp)
    return comps


def cost(adj, col, n):
    c = 0
    for v in range(n):
        a = adj[v] >> (v + 1)
        base = v + 1
        while a:
            low = a & -a
            x = base + low.bit_length() - 1
            a ^= low
            if col[x] == col[v]:
                c += 1
    return c


def opener_witness(adj, col, k, n):
    """Return (X, Y, component mask) of an opening swap, or None."""
    c0 = cost(adj, col, n)
    for X in range(k):
        for Y in range(X + 1, k):
            for comp in kempe_components(adj, col, X, Y, n):
                new = list(col)
                for v in range(n):
                    if comp >> v & 1:
                        new[v] = Y if col[v] == X else X
                assert cost(adj, new, n) == c0  # Kempe swaps are neutral
                if single_move_deltas_min(adj, new, k, n) < 0:
                    return (X, Y, comp)
    return None


def search(n, k, max_edges=None):
    stats = {"n": n, "k": k, "max_edges": max_edges, "size_vectors": 0,
             "strict_configurations": 0, "cost_zero_skipped": 0, "openers": 0,
             "opener_edge_histogram": {}, "first_opener": None}
    for sizes in size_vectors(n, k):
        stats["size_vectors"] += 1
        col = []
        for X, s in enumerate(sizes):
            col += [X] * s
        cls = [0] * k
        for v, X in enumerate(col):
            cls[X] |= 1 << v
        # index strict neighbourhoods of v by their bits below v
        index = []
        empty = False
        for v in range(n):
            lst = strict_neighbourhoods(n, col, cls, v)
            if not lst:
                empty = True
                break
            low = (1 << v) - 1
            d = {}
            for N in lst:
                d.setdefault(N & low, []).append(N)
            index.append(d)
        if empty:
            continue
        adj = [0] * n

        def rec(v, edges):
            if v == n:
                stats["strict_configurations"] += 1
                # A Kempe swap keeps the cost (asserted in opener_witness),
                # and no move can go below cost 0: cost-0 colourings are
                # never openers, so the swap test is skipped for them.
                if cost(adj, col, n) == 0:
                    stats["cost_zero_skipped"] += 1
                    return
                w = opener_witness(adj, col, k, n)
                if w is not None:
                    stats["openers"] += 1
                    h = stats["opener_edge_histogram"]
                    h[edges] = h.get(edges, 0) + 1
                    if stats["first_opener"] is None or edges < stats["first_opener"]["edges"]:
                        el = [[a, b] for a in range(n) for b in range(a + 1, n)
                              if adj[a] >> b & 1]
                        stats["first_opener"] = {
                            "colouring": list(col), "edges": edges,
                            "edge_list": el, "swap_colours": [w[0], w[1]],
                            "swap_component": [x for x in range(n) if w[2] >> x & 1]}
                return
            fixed = 0
            for j in range(v):
                if adj[j] >> v & 1:
                    fixed |= 1 << j
            if max_edges is not None:
                # every strict vertex has degree >= k-1; edges among the
                # vertices v..n-1 must cover what earlier edges do not
                deficit = 0
                for w in range(v, n):
                    have = 0
                    for j in range(v):
                        have += adj[j] >> w & 1
                    if have < k - 1:
                        deficit += k - 1 - have
                if edges + (deficit + 1) // 2 > max_edges:
                    return
            for N in index[v].get(fixed, ()):
                e = edges + popcount(N >> (v + 1))
                if max_edges is not None and e > max_edges:
                    continue
                adj[v] = N
                rec(v + 1, e)
            adj[v] = 0

        rec(0, 0)
    stats["opener_edge_histogram"] = {str(e): c for e, c in
                                      sorted(stats["opener_edge_histogram"].items())}
    stats["min_opener_edges"] = (min(int(e) for e in stats["opener_edge_histogram"])
                                 if stats["openers"] else None)
    return stats


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--k", type=int, required=True)
    ap.add_argument("--n", type=int, required=True)
    ap.add_argument("--max-edges", type=int, default=None)
    args = ap.parse_args()
    t0 = time.time()
    st = search(args.n, args.k, args.max_edges)
    st["seconds"] = round(time.time() - t0, 1)
    print(json.dumps(st, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
