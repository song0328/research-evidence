#!/usr/bin/env python3
"""Check the three-colour Kempe plateau opener in data/kempe_witness_k3.json.

Checks, by direct recomputation from the edge list:
  1. the graph is simple and the colouring uses colours 0..k-1;
  2. every single-vertex recolouring strictly increases the number of
     monochromatic edges (all n*(k-1) moves are listed);
  3. the stated swap set is exactly one connected component of the
     subgraph induced by the two swapped colours;
  4. the swap leaves the set of monochromatic edges unchanged;
  5. the stated recolouring after the swap strictly lowers the cost;
  6. costs match the expected values 1 / 2 / 1 / 0.
Standard library only. Usage: python -I verify_kempe_witness.py [path]
"""
import json
import os
import sys


def mono_edges(edges, col):
    return {(a, b) for a, b in edges if col[a] == col[b]}


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "data", "kempe_witness_k3.json")
    with open(path, encoding="utf-8") as f:
        W = json.load(f)
    n, k, col = W["n"], W["k"], list(W["colouring"])
    edges = [tuple(e) for e in W["edges"]]
    assert len(col) == n and set(col) == set(range(k))
    assert all(0 <= a < b < n for a, b in edges), "edges must be (a,b) with a<b"
    assert len(set(edges)) == len(edges), "repeated edge"
    nbr = {v: set() for v in range(n)}
    for a, b in edges:
        nbr[a].add(b)
        nbr[b].add(a)

    def cost(c):
        return len(mono_edges(edges, c))

    c0 = cost(col)
    moves = []
    for v in range(n):
        for X in range(k):
            if X != col[v]:
                c = list(col)
                c[v] = X
                moves.append((v, X, cost(c)))
    print(f"start cost {c0}; {len(moves)} single moves")
    for v, X, c in moves:
        print(f"  vertex {v} -> colour {X}: cost {c}")
    assert all(c > c0 for _, _, c in moves), "not a strict local optimum"
    best = min(c for _, _, c in moves)

    X, Y = W["swap"]["colours"]
    K = set(W["swap"]["component"])
    # component of the X/Y-induced subgraph containing min(K)
    start = min(K)
    assert col[start] in (X, Y)
    comp, stack = {start}, [start]
    while stack:
        w = stack.pop()
        for x in nbr[w]:
            if x not in comp and col[x] in (X, Y):
                comp.add(x)
                stack.append(x)
    assert comp == K, f"stated set {sorted(K)} is not a Kempe component (got {sorted(comp)})"
    c1 = [(Y if col[v] == X else X) if v in K else col[v] for v in range(n)]
    assert mono_edges(edges, c1) == mono_edges(edges, col), "swap changed monochromatic edges"
    cost1 = cost(c1)
    u, Z = W["improving_move"]["vertex"], W["improving_move"]["new_colour"]
    c2 = list(c1)
    c2[u] = Z
    cost2 = cost(c2)
    print(f"Kempe swap of colours {X},{Y} on component {sorted(K)}: cost {cost1}")
    print(f"recolour vertex {u} to colour {Z}: cost {cost2}")
    exp = W["expected"]
    got = {"start_cost": c0, "best_single_move_cost": best,
           "cost_after_swap": cost1, "final_cost": cost2}
    assert got == exp, (got, exp)
    assert cost2 < cost1 == c0
    print(f"vertices {n}, edges {len(edges)}, colours {k}")
    print("costs start/best-single-move/after-swap/final =",
          f"{c0}/{best}/{cost1}/{cost2}")
    print("KEMPE WITNESS OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
