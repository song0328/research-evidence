"""Produce the two-replica Bernstein certificate for every pair of distinct edges.

Model: random-cluster measure mu(A) = q^k(A) lambda^|A| / Z on a finite simple
graph, k(A) counting components including isolated vertices, common weight
lambda on every edge. Put p = lambda/(1+lambda).

Representation: open each edge independently with probability p and give each
vertex an independent coin that is 1 with probability q. Accept when the coin at
the smallest-labelled vertex of every component of (V, A) is 1. Given A with k
components, exactly k coins are forced and the other n-k are free, so the number
of accepted coin vectors with r ones is C(n-k, r-k). Conditional on acceptance,
the edge set has law mu.

For every pair e<f the script writes the raw count tables of the two events

    L_ef: replica 1 accepted with e open, and replica 2 accepted with f open
    R_ef: replica 1 accepted,             and replica 2 accepted with e,f open

indexed by (open edges in both replicas, ones among coins in both replicas),
of bidegree (2m, 2n), and their difference d = L - R.

Usage:  python -I certify.py --input inputs/K5.json --output my_K5.json
Standard library only. Runtime grows like 2^m.
"""
import argparse
from collections import Counter
from fractions import Fraction
from itertools import combinations
import json
from math import comb
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))
from bernstein_certificate import certify_difference, evaluate_value


def component_count(n, edges, state):
    parent = list(range(n))
    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v
    for i, (u, v) in enumerate(edges):
        if state >> i & 1:
            parent[find(u)] = find(v)
    return len({find(v) for v in range(n)})


def multiply(a, b):
    out = Counter()
    for (j, r), c in a.items():
        for (s, t), d in b.items():
            out[(j+s, r+t)] += c*d
    return out


def encode(a):
    return {f'{j},{r}': c for (j, r), c in sorted(a.items()) if c}


def run(data):
    n = data['vertices']
    edges = data['edges']
    m = len(edges)
    assert len({tuple(sorted(e)) for e in edges}) == m
    assert all(0 <= u < n and 0 <= v < n and u != v for u, v in edges)
    pairs = list(combinations(range(m), 2))
    z = Counter()
    marginal = [Counter() for _ in edges]
    joint = {pair: Counter() for pair in pairs}
    histogram = Counter()
    for state in range(1 << m):
        size = state.bit_count()
        k = component_count(n, edges, state)
        histogram[(size, k)] += 1
        opened = [e for e in range(m) if state >> e & 1]
        for r in range(k, n+1):
            completions = comb(n-k, r-k)
            key = (size, r)
            z[key] += completions
            for e in opened:
                marginal[e][key] += completions
            for pair in combinations(opened, 2):
                joint[pair][key] += completions
    records = []
    for e, f in pairs:
        left = multiply(marginal[e], marginal[f])
        right = multiply(z, joint[(e, f)])
        cert = certify_difference(left, right, [2*m, 2*n])
        midpoint_z = evaluate_value(z, [m, n], [Fraction(1, 2)]*2)
        midpoint_num = evaluate_value({tuple(map(int, k.split(','))): v
                                      for k, v in cert['difference'].items()},
                                     [2*m, 2*n], [Fraction(1, 2)]*2)
        records.append(dict(edges=[e, f], left=encode(left), right=encode(right),
                            certificate=cert,
                            midpoint_covariance=str(-midpoint_num / midpoint_z**2)))
    return dict(name=data['name'], graph=data, source_states=1 << m,
                independent_replica_degrees=[2*m, 2*n],
                exact_transformation='q-component-root coin acceptance; two replicas clear the positive conditional normalization square',
                target='Cov_RC(X_e,X_f) <= 0, 0<q<1, lambda>0; p=lambda/(1+lambda)',
                accepted_counts=encode(z), marginals=[encode(x) for x in marginal],
                joints={f'{e},{f}': encode(tab) for (e, f), tab in joint.items()},
                subset_histogram=encode(histogram), pairs=records,
                summary=dict(edge_pairs=len(records),
                             certified=sum(r['certificate']['status']=='certified_nonnegative' for r in records),
                             uncertified=sum(r['certificate']['status']=='uncertified' for r in records),
                             negative_coefficients=sum(r['certificate']['negative_count'] for r in records)))


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument('--input', required=True)
    ap.add_argument('--output', required=True)
    args = ap.parse_args()
    data = json.loads(Path(args.input).read_text(encoding='utf-8-sig'))
    out = run(data)
    Path(args.output).write_text(json.dumps(out, indent=2), encoding='utf-8', newline='\n')
    print(json.dumps(dict(name=out['name'], **out['summary'])))


if __name__ == '__main__':
    main()
