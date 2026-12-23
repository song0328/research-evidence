"""Independent verifier for the random-cluster edge-correlation certificates.

This file imports neither certify.py nor bernstein_certificate.py. Starting
again from the definition mu(A) = q^k(A) lambda^|A| / Z, it

  1. enumerates all 2^m edge subsets and counts components by breadth-first
     search (isolated vertices count as components);
  2. rebuilds the raw count tables of A0, B_e, B_ef in bidegree (m, n), using
     q^k = sum_{r=k}^{n} C(n-k, r-k) q^r (1-q)^(n-r);
  3. for every pair e<f forms L = B_e * B_f and R = A0 * B_ef (bidegree (2m, 2n))
     and compares every cell of L, R and d = L - R with the declared certificate;
  4. checks that every d_ij >= 0 and that at least one d_ij > 0;
  5. at fixed rational points (q, lambda) evaluates the declared d-table in the
     Bernstein basis and checks the exact identity
         Cov_mu(X_e, X_f) = -C_ef(p, q) / A0(p, q)^2,  p = lambda/(1+lambda),
     against the covariance computed directly from the definition.

Usage
  python -I verify.py                       # manifest + both shipped graphs
  python -I verify.py --input I --certificate C

Exit status: 0 certified (every pair strictly negative, or zero, see output),
1 mismatch (data do not match the definition, or a file hash is wrong),
2 consistent data but some coefficient negative (sign not certified; this is
NOT a counterexample).
"""
import argparse
from collections import Counter, deque
from fractions import Fraction as F
from itertools import combinations
import hashlib
import json
from math import comb
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
GRAPHS = ['K5', 'cube']
POINTS = [(F(1, 2), F(1)), (F(1, 3), F(2)), (F(2, 3), F(1, 2)),
          (F(1, 7), F(1, 10)), (F(9, 10), F(10))]          # interior (q, lambda)
CONTROL = (F(1), F(1))                                   # q = 1: independent edges


def components(n, edges, mask):
    adj = [[] for _ in range(n)]
    for e, (u, v) in enumerate(edges):
        if mask >> e & 1:
            adj[u].append(v)
            adj[v].append(u)
    seen = [False] * n
    count = 0
    for s in range(n):
        if seen[s]:
            continue
        count += 1
        seen[s] = True
        queue = deque([s])
        while queue:
            u = queue.popleft()
            for v in adj[u]:
                if not seen[v]:
                    seen[v] = True
                    queue.append(v)
    return count


def histograms(n, edges):
    """(open edges, components) histograms for all subsets, subsets containing e,
    and subsets containing e and f."""
    m = len(edges)
    pairs = list(combinations(range(m), 2))
    hz, hm, hj = Counter(), [Counter() for _ in edges], {p: Counter() for p in pairs}
    for mask in range(1 << m):
        key = (bin(mask).count('1'), components(n, edges, mask))
        hz[key] += 1
        opened = [e for e in range(m) if mask >> e & 1]
        for e in opened:
            hm[e][key] += 1
        for p in combinations(opened, 2):
            hj[p][key] += 1
    return hz, hm, hj


def elevate(hist, n):
    out = Counter()
    for (a, k), mult in hist.items():
        for r in range(k, n + 1):
            out[a, r] += mult * comb(n - k, r - k)
    return out


def convolve(x, y):
    out = Counter()
    for (i, j), v in x.items():
        for (k, l), w in y.items():
            out[i + k, j + l] += v * w
    return out


def parse(table, d1, d2):
    """Declared sparse table -> dict; returns (dict, number of malformed keys)."""
    out, bad = {}, 0
    for key, v in table.items():
        try:
            i, j = map(int, key.split(','))
        except ValueError:
            bad += 1
            continue
        if not (0 <= i <= d1 and 0 <= j <= d2) or not isinstance(v, int) or isinstance(v, bool):
            bad += 1
            continue
        out[i, j] = v
    return out, bad


def cell_mismatches(actual, declared, d1, d2):
    dec, bad = parse(declared, d1, d2)
    return bad + sum(actual.get((i, j), 0) != dec.get((i, j), 0)
                     for i in range(d1 + 1) for j in range(d2 + 1))


def bernstein(table, d1, d2, p, q):
    return sum((F(c) * p**i * (1 - p)**(d1 - i) * q**j * (1 - q)**(d2 - j)
                for (i, j), c in table.items()), F(0))


def weight(hist, q, lam):
    return sum((mult * q**k * lam**a for (a, k), mult in hist.items()), F(0))


def direct_covariance(hz, he, hf, hef, q, lam):
    z = weight(hz, q, lam)
    return weight(hef, q, lam) / z - weight(he, q, lam) * weight(hf, q, lam) / z**2


def check(graph, cert):
    n, edges = graph['vertices'], graph['edges']
    m = len(edges)
    if not (n > 0 and all(0 <= u < n and 0 <= v < n and u != v for u, v in edges)
            and len({frozenset(e) for e in edges}) == m):
        raise ValueError('input is not a simple graph on vertices 0..n-1')
    d1, d2 = 2 * m, 2 * n
    pairs = list(combinations(range(m), 2))
    problems = []
    if cert.get('graph') != graph:
        problems.append('certificate graph differs from input')
    if cert.get('independent_replica_degrees') != [d1, d2]:
        problems.append('declared bidegree is not (2m, 2n)')
    rows = {}
    for row in cert.get('pairs', []):
        rows.setdefault(tuple(row['edges']), []).append(row)
    if sorted(rows) != pairs or any(len(v) != 1 for v in rows.values()):
        problems.append('pair list is not exactly the distinct edge pairs, each once')

    hz, hm, hj = histograms(n, edges)
    A0, B = elevate(hz, n), [elevate(h, n) for h in hm]
    cells = mismatches = 0
    signs = Counter()
    min_pos = None
    identity_checks = identity_failures = 0
    for (e, f) in pairs:
        L = convolve(B[e], B[f])
        R = convolve(A0, elevate(hj[e, f], n))
        D = {(i, j): L.get((i, j), 0) - R.get((i, j), 0)
             for i in range(d1 + 1) for j in range(d2 + 1)}
        row = rows.get((e, f), [None])[0]
        if row is None:
            mismatches += 1
            continue
        for actual, declared in ((L, row['left']), (R, row['right']),
                                 (D, row['certificate']['difference'])):
            cells += (d1 + 1) * (d2 + 1)
            mismatches += cell_mismatches(actual, declared, d1, d2)
        pos = sum(v > 0 for v in D.values())
        if any(v < 0 for v in D.values()):
            sign = 'uncertified'
        elif pos:
            sign = 'strict_negative'
            min_pos = pos if min_pos is None else min(min_pos, pos)
        else:
            sign = 'zero'
        signs[sign] += 1
        # Exact identity at rational points, using the DECLARED difference table.
        declared_d, _ = parse(row['certificate']['difference'], d1, d2)
        for q, lam in POINTS + [CONTROL]:
            p = lam / (1 + lam)
            a0 = bernstein(A0, m, n, p, q)
            c = bernstein(declared_d, d1, d2, p, q)
            cov = direct_covariance(hz, hm[e], hm[f], hj[e, f], q, lam)
            identity_checks += 1
            ok = a0 > 0 and a0 == (1 - p)**m * weight(hz, q, lam) and cov == -c / a0**2
            if q == 1:
                ok = ok and cov == 0
            elif sign == 'strict_negative':
                ok = ok and cov < 0
            identity_failures += not ok
    if mismatches or identity_failures or problems:
        outcome = 'mismatch'
    elif signs['uncertified']:
        outcome = 'uncertified'
    else:
        outcome = 'certified'
    return dict(name=graph.get('name'), vertices=n, edges=m, subsets=1 << m,
                pairs=len(pairs), bidegree=[d1, d2], cells_compared=cells,
                cell_mismatches=mismatches, structural_problems=problems,
                strict_negative_pairs=signs['strict_negative'], zero_pairs=signs['zero'],
                uncertified_pairs=signs['uncertified'],
                min_positive_coefficients_per_pair=min_pos,
                identity_checks=identity_checks, identity_failures=identity_failures,
                outcome=outcome)


def check_manifest():
    manifest = json.loads((HERE / 'manifest.json').read_text(encoding='utf-8'))
    bad = [path for path, digest in manifest['sha256'].items()
           if not (HERE / path).is_file()
           or hashlib.sha256((HERE / path).read_bytes()).hexdigest() != digest]
    return len(manifest['sha256']), bad


def load(path):
    return json.loads(Path(path).read_text(encoding='utf-8-sig'))


def report(r):
    print(f"{r['name']}: n={r['vertices']} m={r['edges']} subsets={r['subsets']} "
          f"pairs={r['pairs']} bidegree=({r['bidegree'][0]},{r['bidegree'][1]})")
    print(f"  cells compared={r['cells_compared']} mismatches={r['cell_mismatches']} "
          f"structural problems={len(r['structural_problems'])}")
    print(f"  strict negative pairs={r['strict_negative_pairs']} zero pairs={r['zero_pairs']} "
          f"uncertified pairs={r['uncertified_pairs']} "
          f"(min positive coefficients in a pair={r['min_positive_coefficients_per_pair']})")
    print(f"  covariance identity checks={r['identity_checks']} failures={r['identity_failures']}")
    print(f"  outcome={r['outcome']}")


def main():
    ap = argparse.ArgumentParser(description='Independent verifier; see module docstring.')
    ap.add_argument('--input')
    ap.add_argument('--certificate')
    args = ap.parse_args()
    if bool(args.input) != bool(args.certificate):
        ap.error('give both --input and --certificate, or neither')
    results = []
    if args.input:
        results.append(check(load(args.input), load(args.certificate)))
    else:
        count, bad = check_manifest()
        print(f'manifest: {count} files, {len(bad)} hash mismatches' + (f' {bad}' if bad else ''))
        if bad:
            sys.exit(1)
        for name in GRAPHS:
            results.append(check(load(HERE / 'inputs' / f'{name}.json'),
                                 load(HERE / 'certificates' / f'{name}.json')))
    for r in results:
        report(r)
    outcomes = {r['outcome'] for r in results}
    code = 1 if 'mismatch' in outcomes else 2 if 'uncertified' in outcomes else 0
    print('VERDICT:', {0: 'CERTIFIED', 1: 'MISMATCH', 2: 'UNCERTIFIED'}[code])
    sys.exit(code)


if __name__ == '__main__':
    main()
