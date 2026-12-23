"""Producer: compute all results and certificates from the two raw input files.

Usage:  python -I solve.py [--out DIR]

Reads data/Abilene.graphml and data/case14.m (run fetch_data.py first), and writes
three certificate files to DIR (default: regenerated-certificates/).  It never
overwrites the shipped certificates/ unless DIR is given explicitly as
"certificates".  At the end it reports whether DIR is byte-identical to the
shipped certificates/.

Standard library only.  All arithmetic is exact (int and fractions.Fraction).
"""
import hashlib
import itertools
import json
import math
import re
import sys
import time
import xml.etree.ElementTree as ET
from collections import Counter, deque
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
GML = "{http://graphml.graphdrawing.org/xmlns}"
YED = "{http://www.yworks.com/xml/graphml}"


# ---------------------------------------------------------------- exact linear algebra
def rref(rows, ncols):
    """Reduced row echelon form over Q. Returns (nonzero rows, pivot columns)."""
    a = [[Fraction(v) for v in r] for r in rows]
    pivots = []
    h = 0
    for j in range(ncols):
        p = next((i for i in range(h, len(a)) if a[i][j] != 0), None)
        if p is None:
            continue
        a[h], a[p] = a[p], a[h]
        piv = a[h][j]
        a[h] = [v / piv for v in a[h]]
        for i in range(len(a)):
            if i != h and a[i][j] != 0:
                c = a[i][j]
                a[i] = [v - c * w for v, w in zip(a[i], a[h])]
        pivots.append(j)
        h += 1
        if h == len(a):
            break
    return a[:h], pivots


def rank(rows, ncols):
    return len(rref(rows, ncols)[1]) if rows else 0


def first_null_vector(rows, ncols):
    """Kernel vector for the first free column (free variable = 1, other free = 0),
    scaled to a primitive integer vector.  None if the kernel is trivial."""
    if rows:
        r, piv = rref(rows, ncols)
    else:
        r, piv = [], []
    free = [j for j in range(ncols) if j not in piv]
    if not free:
        return None
    f = free[0]
    z = [Fraction(0)] * ncols
    z[f] = Fraction(1)
    for row, p in zip(r, piv):
        z[p] = -row[f]
    den = 1
    for v in z:
        den = den * v.denominator // math.gcd(den, v.denominator)
    zi = [int(v * den) for v in z]
    g = math.gcd(*zi)
    return [v // g for v in zi]


def inverse(rows):
    n = len(rows)
    aug = [[Fraction(v) for v in r] + [Fraction(int(i == j)) for j in range(n)] for i, r in enumerate(rows)]
    r, piv = rref(aug, 2 * n)
    assert piv[:n] == list(range(n)), "matrix is singular"
    return [row[n:] for row in r[:n]]


def det(rows):
    a = [[Fraction(v) for v in r] for r in rows]
    n = len(a)
    d = Fraction(1)
    for j in range(n):
        p = next((i for i in range(j, n) if a[i][j] != 0), None)
        if p is None:
            return Fraction(0)
        if p != j:
            a[j], a[p] = a[p], a[j]
            d = -d
        d *= a[j][j]
        for i in range(j + 1, n):
            if a[i][j] != 0:
                c = a[i][j] / a[j][j]
                a[i] = [v - c * w for v, w in zip(a[i], a[j])]
    return d


def greedy_basis(rows, ncols):
    chosen = []
    for i, r in enumerate(rows):
        if rank([rows[k] for k in chosen] + [r], ncols) > len(chosen):
            chosen.append(i)
    return chosen


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def fstr(rows):
    return [[str(v) for v in r] for r in rows]


# ---------------------------------------------------------------- Abilene
def load_abilene():
    root = ET.parse(HERE / "data" / "Abilene.graphml").getroot()
    labels = {}
    for n in root.findall(f".//{GML}node"):
        labels[n.attrib["id"]] = n.find(f".//{YED}NodeLabel").text.strip()
    nodes = sorted(labels)
    edges = sorted(tuple(sorted((e.attrib["source"], e.attrib["target"]))) for e in root.findall(f".//{GML}edge"))
    assert len(edges) == len(set(edges)), "parallel links"
    assert all(a != b for a, b in edges), "self loop"
    return nodes, edges, labels


def incidence(path, edges):
    used = {tuple(sorted(e)) for e in zip(path, path[1:])}
    return [int(e in used) for e in edges]


def fixed_routes(nodes, edges):
    """One minimum-hop path per unordered pair: breadth-first search from the
    smaller ID, neighbours visited in increasing ID-string order, first path found."""
    adj = {n: [] for n in nodes}
    for a, b in edges:
        adj[a].append(b)
        adj[b].append(a)
    routes = []
    for s, t in itertools.combinations(nodes, 2):
        queue, seen, found = deque([[s]]), {s}, None
        while queue:
            p = queue.popleft()
            if p[-1] == t:
                found = p
                break
            for v in sorted(adj[p[-1]]):
                if v not in seen:
                    seen.add(v)
                    queue.append(p + [v])
        routes.append({"ends": [s, t], "path": found})
    return routes


def simple_paths(nodes, edges):
    adj = {n: set() for n in nodes}
    for a, b in edges:
        adj[a].add(b)
        adj[b].add(a)
    out = []
    for s, t in itertools.combinations(nodes, 2):
        def dfs(p):
            if p[-1] == t:
                out.append({"ends": [s, t], "path": p})
                return
            for v in sorted(adj[p[-1]] - set(p)):
                dfs(p + [v])
        dfs([s])
    return out, adj


def abilene(nodes, edges, labels):
    d = len(edges)
    routes = fixed_routes(nodes, edges)
    for r in routes:
        r["row"] = incidence(r["path"], edges)

    def rows_for(M):
        return [r["row"] for r in routes if set(r["ends"]) <= set(M)]

    census, optima, witnesses = [], [], []
    for k in range(len(nodes) + 1):
        hist = Counter()
        for M in itertools.combinations(nodes, k):
            rk = rank(rows_for(M), d)
            hist[rk] += 1
            if k == len(nodes) - 1 and rk == d:
                optima.append(list(M))
        census.append({"size": k, "sets": sum(hist.values()), "rank_histogram": {str(a): b for a, b in sorted(hist.items())}})
    # minimum size is the first k with a full-rank set
    kmin = next(c["size"] for c in census if str(d) in c["rank_histogram"])
    assert kmin == len(nodes) - 1
    for k in (kmin - 1, kmin):
        for M in itertools.combinations(nodes, k):
            if list(M) in optima:
                continue
            z = first_null_vector(rows_for(M), d)
            assert z is not None and all(dot(r, z) == 0 for r in rows_for(M))
            witnesses.append({"monitors": list(M), "z": z})
    recover = []
    for M in optima:
        avail = [r for r in routes if set(r["ends"]) <= set(M)]
        b = greedy_basis([r["row"] for r in avail], d)
        B = [avail[i]["row"] for i in b]
        recover.append({"monitors": M, "available_paths": len(avail),
                        "basis_paths": [avail[i]["path"] for i in b],
                        "determinant": str(det(B)), "inverse": fstr(inverse(B))})
    # Explicit positive pair of delay vectors for the set without Houston (n5) and Washington DC (n9).
    M = [n for n in nodes if n not in ("n5", "n9")]
    z = next(w["z"] for w in witnesses if w["monitors"] == M)
    eps = Fraction(1, 2 * max(abs(v) for v in z))
    x0 = [Fraction(1)] * d
    x1 = [a + eps * v for a, v in zip(x0, z)]
    ext_z = z
    add = next(r for r in routes if set(r["ends"]) <= set(M) | {"n9"} and dot(r["row"], ext_z) != 0)
    # tie statistics of the fixed policy
    all_paths, adj = simple_paths(nodes, edges)
    ties = 0
    for s, t in itertools.combinations(nodes, 2):
        lens = [len(p["path"]) for p in all_paths if p["ends"] == [s, t]]
        if lens.count(min(lens)) > 1:
            ties += 1
    fixed = {
        "policy": "one minimum-hop path per unordered pair {s,t} with s<t as ID strings; among minimum-hop paths from s the lexicographically smallest sequence of ID strings",
        "routes": [{"ends": r["ends"], "path": r["path"]} for r in routes],
        "pairs_with_tied_minimum_hop_paths": ties,
        "census": census, "minimum_monitors": kmin, "optimal_sets": optima,
        "recovery": recover,
        "nullspace_witnesses": witnesses,
        "positive_example": {"monitors": M, "z": z, "x0": [str(v) for v in x0], "x1": [str(v) for v in x1],
                             "adding_n9_separates_with_path": add["path"]},
    }

    # ---------------- programmable routing
    for p in all_paths:
        p["row"] = incidence(p["path"], edges)
    deg2 = [n for n in nodes if len(adj[n]) == 2]
    lower = []
    for v in deg2:
        inc = [i for i, e in enumerate(edges) if v in e]
        z = [0] * d
        z[inc[0]], z[inc[1]] = 1, -1
        assert all(dot(p["row"], z) == 0 for p in all_paths if v not in p["ends"])
        lower.append({"vertex": v, "links": [list(edges[i]) for i in inc], "z": z})
    prog_census = []
    for k in range(len(deg2) + 1):
        hist = Counter()
        for M in itertools.combinations(nodes, k):
            hist[rank([p["row"] for p in all_paths if set(p["ends"]) <= set(M)], d)] += 1
        prog_census.append({"size": k, "sets": sum(hist.values()), "rank_histogram": {str(a): b for a, b in sorted(hist.items())}})
    avail = [p for p in all_paths if set(p["ends"]) <= set(deg2)]
    b = greedy_basis([p["row"] for p in avail], d)
    B = [avail[i]["row"] for i in b]
    # witness-driven construction starting from the fixed-policy paths among the same five monitors
    current = [r["row"] for r in routes if set(r["ends"]) <= set(deg2)]
    start_rank = rank(current, d)
    steps = []
    while rank(current, d) < d:
        z = first_null_vector(current, d)
        cand = [p for p in avail if dot(p["row"], z) != 0]
        choice = min(cand, key=lambda p: (len(p["path"]), p["path"]))
        before = rank(current, d)
        current.append(choice["row"])
        steps.append({"z": z, "added_path": choice["path"], "rank_before": before, "rank_after": rank(current, d)})
    shortest_rows = [r for r in routes if set(r["ends"]) <= set(deg2)]
    sb = greedy_basis([r["row"] for r in shortest_rows], d)
    constructed = [shortest_rows[i]["path"] for i in sb] + [s["added_path"] for s in steps]
    constructed_det = det([incidence(p, edges) for p in constructed])
    programmable = {
        "policy": "any simple path whose two distinct end vertices are monitors",
        "simple_paths": len(all_paths),
        "degree_two_vertices": deg2,
        "lower_bound_witnesses": lower,
        "census_up_to_five": prog_census,
        "monitors": deg2,
        "available_paths": len(avail),
        "basis_paths": [avail[i]["path"] for i in b],
        "determinant": str(det(B)),
        "inverse": fstr(inverse(B)),
        "witness_driven_construction": {
            "start": "the fixed-policy paths between pairs of the five monitors",
            "start_paths": len(shortest_rows), "start_rank": start_rank, "steps": steps,
            "independent_start_paths": [shortest_rows[i]["path"] for i in sb],
            "resulting_14_paths_determinant": str(constructed_det),
        },
    }
    return fixed, programmable


# ---------------------------------------------------------------- IEEE 14-bus
def load_case14():
    text = (HERE / "data" / "case14.m").read_text(encoding="utf-8")
    block = re.search(r"mpc\.branch\s*=\s*\[(.*?)\];", text, re.S).group(1)
    branches = []
    for line in block.splitlines():
        f = line.split("%", 1)[0].replace(";", "").split()
        if not f:
            continue
        fb, tb = int(f[0]), int(f[1])
        x, tap, shift, status = Fraction(f[3]), Fraction(f[8]), Fraction(f[9]), int(f[10])
        assert status == 1 and shift == 0
        tap = tap if tap != 0 else Fraction(1)
        branches.append({"from": fb, "to": tb, "x": str(x), "tap": str(tap), "b": 1 / (x * tap)})
    assert len(branches) == 20
    assert len({tuple(sorted((b["from"], b["to"]))) for b in branches}) == 20
    return branches


def ieee(branches):
    n = 14
    rows = []
    for br in branches:
        a = [Fraction(0)] * (n - 1)
        if br["from"] != 1:
            a[br["from"] - 2] += br["b"]
        if br["to"] != 1:
            a[br["to"] - 2] -= br["b"]
        rows.append(a)

    def active(S):
        return [i for i, br in enumerate(branches) if br["from"] in S or br["to"] in S]

    def components(ids):
        parent = list(range(n + 1))

        def root(v):
            while parent[v] != v:
                v = parent[v]
            return v
        for i in ids:
            parent[root(branches[i]["from"])] = root(branches[i]["to"])
        groups = {}
        for v in range(1, n + 1):
            groups.setdefault(root(v), []).append(v)
        return sorted(groups.values())

    census, optima = [], []
    kmin = None
    for k in range(n + 1):
        hist = Counter()
        for S in itertools.combinations(range(1, n + 1), k):
            ids = active(S)
            rk = rank([rows[i] for i in ids], n - 1)
            assert rk == n - len(components(ids))
            hist[rk] += 1
            if rk == n - 1:
                optima.append(list(S))
        census.append({"size": k, "sets": sum(hist.values()), "rank_histogram": {str(a): b for a, b in sorted(hist.items())}})
        if optima:
            kmin = k
            break
    witnesses = []
    for k in (kmin - 1, kmin):
        for S in itertools.combinations(range(1, n + 1), k):
            if list(S) in optima:
                continue
            comp = next(c for c in components(active(S)) if 1 not in c)
            z = [int(v in comp) for v in range(2, n + 1)]
            assert all(dot(rows[i], z) == 0 for i in active(S))
            witnesses.append({"stations": list(S), "z": z})
    recover = []
    for S in optima:
        ids = active(S)
        b = greedy_basis([rows[i] for i in ids], n - 1)
        B = [rows[ids[i]] for i in b]
        recover.append({"stations": S, "measured_branches_1based": [i + 1 for i in ids],
                        "basis_branches_1based": [ids[i] + 1 for i in b],
                        "determinant": str(det(B)), "inverse": fstr(inverse(B))})
    near = max((list(S) for S in itertools.combinations(range(1, n + 1), kmin - 1)),
               key=lambda S: rank([rows[i] for i in active(S)], n - 1))
    near_rank = rank([rows[i] for i in active(near)], n - 1)
    zc = next(c for c in components(active(near)) if 1 not in c)
    z = [int(v in zc) for v in range(2, n + 1)]
    fixes = []
    for bus in range(1, n + 1):
        if bus in near:
            continue
        sep = [i for i in active([bus]) if dot(rows[i], z) != 0]
        if sep:
            fixes.append({"add_station": bus, "separating_branch_1based": sep[0] + 1,
                          "a_dot_z": str(dot(rows[sep[0]], z)),
                          "rank_after": rank([rows[i] for i in active(near + [bus])], n - 1)})
    return {
        "model": "DC flow p_e = (theta_f - theta_t)/(x_e * tap_e), theta_1 = 0, unknowns theta_2..theta_14; a station at bus v measures p_e for every branch e incident to v",
        "branches": [{"from": b["from"], "to": b["to"], "x": b["x"], "tap": b["tap"], "susceptance": str(b["b"])} for b in branches],
        "census": census, "minimum_stations": kmin, "optimal_sets": optima,
        "recovery": recover, "nullspace_witnesses": witnesses,
        "near_miss": {"stations": near, "rank": near_rank, "z": z, "single_station_fixes": fixes},
    }


def main(argv):
    out = HERE / "regenerated-certificates"
    if "--out" in argv:
        out = Path(argv[argv.index("--out") + 1])
        if not out.is_absolute():
            out = HERE / out
    for f in ("Abilene.graphml", "case14.m"):
        if not (HERE / "data" / f).exists():
            print(f"data/{f} missing: run  python -I fetch_data.py  first")
            return 1
    # Parse only the pinned bytes.
    pinned = json.loads((HERE / "data" / "sources.json").read_text(encoding="utf-8"))
    for f, info in pinned.items():
        if hashlib.sha256((HERE / "data" / f).read_bytes()).hexdigest() != info["sha256"]:
            print(f"data/{f} does not match its pinned SHA-256")
            return 1
    t0 = time.perf_counter()
    nodes, edges, labels = load_abilene()
    fixed, programmable = abilene(nodes, edges, labels)
    graph = {"nodes": nodes, "labels": labels, "links": [list(e) for e in edges],
             "source_sha256": hashlib.sha256((HERE / "data" / "Abilene.graphml").read_bytes()).hexdigest()}
    t1 = time.perf_counter()
    grid = ieee(load_case14())
    grid["source_sha256"] = hashlib.sha256((HERE / "data" / "case14.m").read_bytes()).hexdigest()
    t2 = time.perf_counter()
    out.mkdir(parents=True, exist_ok=True)
    docs = {"abilene_fixed.json": dict(graph, **fixed),
            "abilene_programmable.json": dict(graph, **programmable),
            "ieee14.json": grid}
    for name, doc in docs.items():
        (out / name).write_text(json.dumps(doc, indent=1, ensure_ascii=True) + "\n", encoding="utf-8", newline="\n")
    print(f"Abilene: {len(nodes)} nodes, {len(edges)} links, {len(fixed['routes'])} fixed routes, "
          f"{programmable['simple_paths']} simple paths")
    print(f"  fixed policy: {sum(c['sets'] for c in fixed['census'])} monitor sets ranked; "
          f"best rank with 9 monitors = {max(int(k) for k in fixed['census'][9]['rank_histogram'])} "
          f"({fixed['census'][9]['rank_histogram'].get('13', 0)} sets); minimum = {fixed['minimum_monitors']}; "
          f"optima = {fixed['optimal_sets']}; basis determinants = {[r['determinant'] for r in fixed['recovery']]}")
    print(f"  programmable: degree-2 vertices = {programmable['degree_two_vertices']}; "
          f"full-rank 5-sets = {programmable['census_up_to_five'][5]['rank_histogram'].get('14', 0)}; "
          f"basis determinant = {programmable['determinant']}; witness-driven steps = "
          f"{len(programmable['witness_driven_construction']['steps'])} "
          f"(rank {programmable['witness_driven_construction']['start_rank']} -> 14, determinant "
          f"{programmable['witness_driven_construction']['resulting_14_paths_determinant']})")
    print(f"IEEE 14-bus: {sum(c['sets'] for c in grid['census'])} station sets ranked; minimum = "
          f"{grid['minimum_stations']}; optima = {grid['optimal_sets']}; near miss {grid['near_miss']['stations']} "
          f"rank {grid['near_miss']['rank']}")
    print(f"time: Abilene {t1 - t0:.1f}s, IEEE {t2 - t1:.1f}s")
    shipped = HERE / "certificates"
    if out.resolve() != shipped.resolve() and shipped.exists():
        same = all((out / n).read_bytes() == (shipped / n).read_bytes() for n in docs)
        print("regenerated certificates are byte-identical to certificates/" if same
              else "REGENERATED CERTIFICATES DIFFER from certificates/")
        return 0 if same else 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
