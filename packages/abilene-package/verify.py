"""Independent checker for every claim of the note.

Usage:  python -I verify.py [--no-manifest]

Does not import solve.py.  It re-reads the two raw input files (whose SHA-256
values are hard-coded below), rebuilds the observation rows with its own parser,
its own path enumeration and its own exact elimination, and checks the three
certificate files in certificates/.  Exit status 0 means every check passed;
any failure prints "VERIFICATION FAILED: <reason>" and exits with status 1.

--no-manifest skips the byte-level manifest comparison so that the mathematical
checks alone can be exercised (used by the tamper tests).
"""
import hashlib
import json
import sys
import time
import xml.etree.ElementTree as ET
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent
PINNED = {
    "Abilene.graphml": "cfe93d6f1f07d6f0cc8c3d602172bdd25c0db800faf8ca407735fba54060fff9",
    "case14.m": "2ffc4e1b734ae6c5e92dbe68b4e36010ed695a4bbcc4d065c74c4fbc39fcf3c1",
}


class Fail(Exception):
    pass


def need(cond, msg):
    if not cond:
        raise Fail(msg)


# ------------------------------------------------------------ arithmetic (own implementation)
def rank_of(rows):
    """Forward Gaussian elimination over Q without row normalisation."""
    m = [[Q(v) for v in r] for r in rows]
    r = 0
    ncol = len(m[0]) if m else 0
    for c in range(ncol):
        piv = None
        for i in range(r, len(m)):
            if m[i][c]:
                piv = i
                break
        if piv is None:
            continue
        m[r], m[piv] = m[piv], m[r]
        for i in range(r + 1, len(m)):
            if m[i][c]:
                f = m[i][c] / m[r][c]
                m[i] = [a - f * b for a, b in zip(m[i], m[r])]
        r += 1
    return r


def determinant(rows):
    m = [[Q(v) for v in r] for r in rows]
    n, sign, prod = len(m), 1, Q(1)
    for c in range(n):
        piv = next((i for i in range(c, n) if m[i][c]), None)
        if piv is None:
            return Q(0)
        if piv != c:
            m[c], m[piv] = m[piv], m[c]
            sign = -sign
        prod *= m[c][c]
        for i in range(c + 1, n):
            if m[i][c]:
                f = m[i][c] / m[c][c]
                m[i] = [a - f * b for a, b in zip(m[i], m[c])]
    return sign * prod


def matmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b))) for j in range(len(b[0]))] for i in range(len(a))]


def check_inverse(B, inv_strings, label):
    n = len(B)
    need(len(inv_strings) == n and all(len(r) == n for r in inv_strings), f"{label}: inverse has wrong shape")
    inv = [[Q(v) for v in r] for r in inv_strings]
    Bq = [[Q(v) for v in r] for r in B]
    I = [[Q(int(i == j)) for j in range(n)] for i in range(n)]
    need(matmul(Bq, inv) == I, f"{label}: B * inverse is not the identity")
    need(matmul(inv, Bq) == I, f"{label}: inverse * B is not the identity")
    return 2 * n * n


def annihilates(rows, z):
    return all(sum(Q(a) * b for a, b in zip(r, z)) == 0 for r in rows)


# ------------------------------------------------------------ manifest and data
def check_manifest():
    man = json.loads((HERE / "manifest.json").read_text(encoding="utf-8"))
    listed = man["sha256"]
    for rel, digest in listed.items():
        p = HERE / rel
        need(p.is_file(), f"manifest lists a missing file: {rel}")
        need(hashlib.sha256(p.read_bytes()).hexdigest() == digest, f"manifest hash mismatch: {rel}")
    skip_dirs = {"__pycache__", "regenerated-certificates"}
    present = set()
    for p in HERE.rglob("*"):
        rel = p.relative_to(HERE).as_posix()
        if p.is_dir() or rel == "manifest.json" or set(p.relative_to(HERE).parts) & skip_dirs:
            continue
        if rel in ("data/Abilene.graphml", "data/case14.m"):
            continue
        present.add(rel)
    need(present == set(listed), f"files not covered by the manifest: {sorted(present ^ set(listed))}")
    return len(listed)


def check_data():
    for name, digest in PINNED.items():
        p = HERE / "data" / name
        need(p.is_file(), f"data/{name} is missing; run  python -I fetch_data.py")
        need(hashlib.sha256(p.read_bytes()).hexdigest() == digest, f"data/{name} does not match the pinned SHA-256")


# ------------------------------------------------------------ Abilene
def read_graph():
    tree = ET.parse(HERE / "data" / "Abilene.graphml")
    ns = "{http://graphml.graphdrawing.org/xmlns}"
    nodes = sorted(el.get("id") for el in tree.iter(ns + "node"))
    links = sorted(tuple(sorted((el.get("source"), el.get("target")))) for el in tree.iter(ns + "edge"))
    labels = {}
    for el in tree.iter(ns + "node"):
        texts = [t.text for t in el.iter("{http://www.yworks.com/xml/graphml}NodeLabel")]
        labels[el.get("id")] = texts[0].strip()
    return nodes, links, labels


def all_simple_paths(nodes, links):
    nbr = {v: set() for v in nodes}
    for a, b in links:
        nbr[a].add(b)
        nbr[b].add(a)
    out = {}
    for s, t in combinations(nodes, 2):
        found, stack = [], [(s, (s,))]
        while stack:
            v, path = stack.pop()
            if v == t:
                found.append(list(path))
                continue
            for w in nbr[v]:
                if w not in path:
                    stack.append((w, path + (w,)))
        out[(s, t)] = found
    return out, nbr


def row_of(path, links):
    pairs = [frozenset(p) for p in zip(path, path[1:])]
    return [pairs.count(frozenset(e)) for e in links]


def is_simple_path(path, nbr):
    return len(path) >= 2 and len(set(path)) == len(path) and all(b in nbr[a] for a, b in zip(path, path[1:]))


def verify_abilene(stats):
    nodes, links, labels = read_graph()
    need(len(nodes) == 11 and len(links) == 14, "Abilene: expected 11 nodes and 14 links")
    need(len(set(links)) == 14 and all(a != b for a, b in links), "Abilene: parallel link or loop")
    d = len(links)
    paths, nbr = all_simple_paths(nodes, links)
    stats["abilene_simple_paths"] = sum(len(v) for v in paths.values())

    # ---- fixed policy: lexicographically least minimum-hop path, from the smaller ID
    route = {}
    for (s, t), ps in paths.items():
        route[(s, t)] = min(ps, key=lambda p: (len(p), p))
    stats["abilene_tied_pairs"] = sum(1 for ps in paths.values()
                                      if sum(len(p) == min(map(len, ps)) for p in ps) > 1)
    fx = json.loads((HERE / "certificates" / "abilene_fixed.json").read_text(encoding="utf-8"))
    need(fx["nodes"] == nodes and [tuple(e) for e in fx["links"]] == links, "fixed: node or link list differs from raw file")
    need(fx["labels"] == labels, "fixed: labels differ from raw file")
    need([(tuple(r["ends"]), r["path"]) for r in fx["routes"]] == [(k, route[k]) for k in sorted(route)],
         "fixed: route list differs from the recomputed policy")

    def rows_for(M):
        return [row_of(route[k], links) for k in sorted(route) if set(k) <= set(M)]

    # census recomputed independently
    census = []
    for k in range(len(nodes) + 1):
        hist = {}
        for M in combinations(nodes, k):
            r = rank_of(rows_for(M))
            hist[str(r)] = hist.get(str(r), 0) + 1
        census.append({"size": k, "sets": sum(hist.values()),
                       "rank_histogram": dict(sorted(hist.items(), key=lambda kv: int(kv[0])))})
    need(census == fx["census"], "fixed: rank census differs")
    stats["abilene_fixed_sets_ranked"] = sum(c["sets"] for c in census)

    optima = [list(M) for M in combinations(nodes, 10) if rank_of(rows_for(M)) == d]
    need(optima == fx["optimal_sets"], "fixed: optimal sets differ")
    need(fx["minimum_monitors"] == 10, "fixed: minimum must be 10")
    # nullspace witnesses: every 9-set and every non-optimal 10-set
    wit = {tuple(w["monitors"]): w["z"] for w in fx["nullspace_witnesses"]}
    expected = [M for M in combinations(nodes, 9)] + [M for M in combinations(nodes, 10) if list(M) not in optima]
    need(set(wit) == set(expected), "fixed: witness list does not cover exactly the 9-sets and non-optimal 10-sets")
    for M, z in wit.items():
        need(len(z) == d and all(isinstance(v, int) for v in z) and any(z), f"fixed: witness for {M} is not a nonzero integer vector")
        need(annihilates(rows_for(M), z), f"fixed: witness for {M} is not in the kernel")
    stats["abilene_fixed_witnesses"] = len(wit)
    # recovery certificates
    entries = 0
    for rec, M in zip(fx["recovery"], optima):
        need(rec["monitors"] == M, "fixed: recovery certificate for wrong set")
        allowed = {tuple(route[k]) for k in route if set(k) <= set(M)}
        need(all(tuple(p) in allowed for p in rec["basis_paths"]) and len(rec["basis_paths"]) == d,
             "fixed: basis path is not an available fixed route")
        B = [row_of(p, links) for p in rec["basis_paths"]]
        need(str(determinant(B)) == rec["determinant"] and determinant(B) != 0, "fixed: determinant mismatch")
        entries += check_inverse(B, rec["inverse"], "fixed")
    stats["abilene_fixed_inverse_entries"] = entries
    stats["abilene_fixed_determinants"] = [r["determinant"] for r in fx["recovery"]]
    # explicit positive pair
    ex = fx["positive_example"]
    x0, x1 = [Q(v) for v in ex["x0"]], [Q(v) for v in ex["x1"]]
    need(min(x0 + x1) > 0 and x0 != x1, "fixed: example delays not positive and distinct")
    for r in rows_for(ex["monitors"]):
        need(sum(a * b for a, b in zip(r, x0)) == sum(a * b for a, b in zip(r, x1)), "fixed: example observations differ")
    stats["abilene_fixed_best_rank_9"] = max(int(k) for k in census[9]["rank_histogram"])

    # ---- programmable policy
    pg = json.loads((HERE / "certificates" / "abilene_programmable.json").read_text(encoding="utf-8"))
    need(pg["nodes"] == nodes and [tuple(e) for e in pg["links"]] == links, "programmable: graph differs")
    deg2 = sorted(v for v in nodes if len(nbr[v]) == 2)
    need(deg2 == pg["degree_two_vertices"] == pg["monitors"], "programmable: degree-two set differs")
    flat = [p for ps in paths.values() for p in ps]
    need(len(flat) == pg["simple_paths"], "programmable: simple path count differs")
    for v in deg2:
        e, f = [i for i, l in enumerate(links) if v in l]
        z = [0] * d
        z[e], z[f] = 1, -1
        need(annihilates([row_of(p, links) for p in flat if v not in (p[0], p[-1])], z),
             f"programmable: degree-two direction at {v} is visible")
    basis = pg["basis_paths"]
    need(len(basis) == d, "programmable: need 14 paths")
    for p in basis:
        need(is_simple_path(p, nbr), f"programmable: {p} is not a simple path of the graph")
        need(p[0] in deg2 and p[-1] in deg2 and p[0] != p[-1], f"programmable: {p} does not join two monitors")
    B = [row_of(p, links) for p in basis]
    need(determinant(B) == Q(pg["determinant"]) != 0, "programmable: determinant mismatch")
    stats["abilene_programmable_inverse_entries"] = check_inverse(B, pg["inverse"], "programmable")
    stats["abilene_programmable_determinant"] = pg["determinant"]
    # witness-driven construction: each z kills all current rows, the added path sees it, ranks as stated
    wc = pg["witness_driven_construction"]
    cur = [row_of(route[k], links) for k in sorted(route) if set(k) <= set(deg2)]
    need(rank_of(cur) == wc["start_rank"], "programmable: start rank differs")
    for st in wc["steps"]:
        p = st["added_path"]
        need(is_simple_path(p, nbr) and p[0] in deg2 and p[-1] in deg2, "programmable: added path invalid")
        need(annihilates(cur, st["z"]) and any(st["z"]), "programmable: step direction is not an ambiguity")
        need(sum(a * b for a, b in zip(row_of(p, links), st["z"])) != 0, "programmable: added path does not see z")
        need(rank_of(cur) == st["rank_before"], "programmable: rank_before differs")
        cur.append(row_of(p, links))
        need(rank_of(cur) == st["rank_after"] == st["rank_before"] + 1, "programmable: rank_after differs")
    need(rank_of(cur) == d, "programmable: construction does not reach rank 14")
    built = [row_of(p, links) for p in wc["independent_start_paths"]] + [row_of(s["added_path"], links) for s in wc["steps"]]
    need(len(built) == d and determinant(built) == Q(wc["resulting_14_paths_determinant"]) != 0,
         "programmable: constructed 14-path determinant differs")
    # every set with five monitors other than deg2 misses a degree-two vertex
    stats["abilene_programmable_other_5sets"] = sum(1 for M in combinations(nodes, 5) if set(M) != set(deg2))
    need(all(set(deg2) - set(M) for M in combinations(nodes, 5) if set(M) != set(deg2)), "programmable: uniqueness")


# ------------------------------------------------------------ IEEE 14-bus
def read_case14():
    lines = (HERE / "data" / "case14.m").read_text(encoding="utf-8").splitlines()
    start = lines.index("mpc.branch = [") + 1
    end = next(i for i in range(start, len(lines)) if lines[i].strip() == "];")
    out = []
    for ln in lines[start:end]:
        f = ln.strip().rstrip(";").split()
        fb, tb, x, ratio, angle, status = int(f[0]), int(f[1]), Q(f[3]), Q(f[8]), Q(f[9]), int(f[10])
        need(status == 1 and angle == 0 and x > 0, "IEEE: unexpected branch status, shift or reactance")
        tap = ratio if ratio else Q(1)
        out.append((fb, tb, 1 / (x * tap)))
    return out


def verify_ieee(stats):
    br = read_case14()
    need(len(br) == 20, "IEEE: expected 20 branches")
    cert = json.loads((HERE / "certificates" / "ieee14.json").read_text(encoding="utf-8"))
    need([(b["from"], b["to"], Q(b["susceptance"])) for b in cert["branches"]] == br, "IEEE: branch data differ")

    def row(i):
        fb, tb, b = br[i]
        r = [Q(0)] * 14
        r[fb - 1] += b
        r[tb - 1] -= b
        return r[1:]  # drop theta_1 = 0

    rows = [row(i) for i in range(20)]

    def meas(S):
        return [i for i, (fb, tb, _) in enumerate(br) if fb in S or tb in S]

    def n_components(ids):
        label = {v: v for v in range(1, 15)}
        changed = True
        while changed:
            changed = False
            for i in ids:
                a, b = br[i][0], br[i][1]
                m = min(label[a], label[b])
                if label[a] != m or label[b] != m:
                    label[a] = label[b] = m
                    changed = True
        return len(set(label.values()))

    census = []
    for k in range(5):
        hist = {}
        for S in combinations(range(1, 15), k):
            ids = meas(S)
            r = rank_of([rows[i] for i in ids])
            need(r == 14 - n_components(ids), f"IEEE: rank formula fails for {S}")
            hist[str(r)] = hist.get(str(r), 0) + 1
        census.append({"size": k, "sets": sum(hist.values()),
                       "rank_histogram": dict(sorted(hist.items(), key=lambda kv: int(kv[0])))})
    need(census == cert["census"], "IEEE: rank census differs")
    stats["ieee_sets_ranked"] = sum(c["sets"] for c in census)
    optima = [list(S) for S in combinations(range(1, 15), 4) if rank_of([rows[i] for i in meas(S)]) == 13]
    need(optima == cert["optimal_sets"] and cert["minimum_stations"] == 4, "IEEE: optimal sets differ")
    wit = {tuple(w["stations"]): w["z"] for w in cert["nullspace_witnesses"]}
    expected = list(combinations(range(1, 15), 3)) + [S for S in combinations(range(1, 15), 4) if list(S) not in optima]
    need(set(wit) == set(expected), "IEEE: witness list does not cover exactly the 3-sets and non-optimal 4-sets")
    for S, z in wit.items():
        need(len(z) == 13 and all(isinstance(v, int) for v in z) and any(z), f"IEEE: witness for {S} is not a nonzero integer vector")
        need(annihilates([rows[i] for i in meas(S)], z), f"IEEE: witness for {S} is not in the kernel")
    stats["ieee_witnesses"] = len(wit)
    entries = 0
    for rec, S in zip(cert["recovery"], optima):
        need(rec["stations"] == S, "IEEE: recovery certificate for wrong set")
        ids = [b - 1 for b in rec["basis_branches_1based"]]
        need(len(ids) == 13 and set(ids) <= set(meas(S)), "IEEE: basis uses an unmeasured branch")
        B = [rows[i] for i in ids]
        need(determinant(B) == Q(rec["determinant"]) != 0, "IEEE: determinant mismatch")
        entries += check_inverse(B, rec["inverse"], "IEEE")
    stats["ieee_inverse_entries"] = entries
    nm = cert["near_miss"]
    need(annihilates([rows[i] for i in meas(nm["stations"])], nm["z"]) and any(nm["z"]), "IEEE: near-miss witness")
    need(rank_of([rows[i] for i in meas(nm["stations"])]) == nm["rank"] == 12, "IEEE: near-miss rank")
    # domain example: theta = 0 and theta' = z/100 both lie in [-1/10, 1/10]^13
    need(all(abs(Q(v, 100)) <= Q(1, 10) for v in nm["z"]), "IEEE: near-miss example outside domain")


def main(argv):
    t0 = time.perf_counter()
    stats = {}
    try:
        if "--no-manifest" not in argv:
            stats["manifest_files"] = check_manifest()
        check_data()
        verify_abilene(stats)
        verify_ieee(stats)
    except Fail as exc:
        print(f"VERIFICATION FAILED: {exc}")
        return 1
    except OSError as exc:
        print(f"VERIFICATION FAILED: cannot read a required file ({exc})")
        return 1
    except (KeyError, ValueError, TypeError, IndexError, ZeroDivisionError, json.JSONDecodeError) as exc:
        print(f"VERIFICATION FAILED: malformed certificate ({type(exc).__name__}: {exc})")
        return 1
    for k, v in stats.items():
        print(f"{k}: {v}")
    print(f"elapsed_seconds: {time.perf_counter() - t0:.1f}")
    print("ALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
