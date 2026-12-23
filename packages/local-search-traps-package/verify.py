#!/usr/bin/env python3
"""Run every check in this package.

  python -I verify.py          manifest + witnesses + family + TSP + census
                               + the short minimality searches (about 1 min)
  python -I verify.py --full   additionally the long minimality searches
                               listed in data/minimality_expected.json (about 6 min)

Each check is run as a separate `python -I` process; the run stops at the
first failure and exits non-zero. Standard library only.
"""
import hashlib
import json
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))


def check_manifest():
    with open(os.path.join(HERE, "manifest.json"), encoding="utf-8") as f:
        man = json.load(f)
    listed = man["sha256"]
    present = set()
    for root, _, files in os.walk(HERE):
        for name in files:
            if "__pycache__" in root:
                continue
            rel = os.path.relpath(os.path.join(root, name), HERE).replace(os.sep, "/")
            if rel != "manifest.json":
                present.add(rel)
    bad = []
    for rel in sorted(set(listed) | present):
        if rel not in listed:
            bad.append(f"unlisted file {rel}")
            continue
        if rel not in present:
            bad.append(f"missing file {rel}")
            continue
        with open(os.path.join(HERE, rel), "rb") as f:
            h = hashlib.sha256(f.read()).hexdigest()
        if h != listed[rel]:
            bad.append(f"hash mismatch {rel}")
    if bad:
        print("MANIFEST FAILED:\n  " + "\n  ".join(bad))
        return False
    print(f"manifest OK ({len(listed)} files)")
    return True


def run(args):
    cmd = [sys.executable, "-I"] + args
    print("$ python -I " + " ".join(args), flush=True)
    t0 = time.time()
    p = subprocess.run(cmd, cwd=HERE, capture_output=True, text=True)
    sys.stdout.write(p.stdout)
    if p.returncode != 0:
        sys.stdout.write(p.stderr)
        print(f"FAILED (exit {p.returncode})")
        return None
    print(f"  [{time.time() - t0:.1f} s]")
    return p.stdout


def main():
    full = "--full" in sys.argv[1:]
    if not check_manifest():
        return 1
    for script in ("verify_kempe_witness.py", "verify_kempe_family.py",
                   "verify_tsp_trap.py", "check_mixed_escape.py",
                   "census_tsp_metric.py"):
        if run([script]) is None:
            return 1
    with open(os.path.join(HERE, "data", "minimality_expected.json"), encoding="utf-8") as f:
        cases = json.load(f)["cases"]
    keys = ("strict_configurations", "openers", "min_opener_edges", "opener_edge_histogram")
    for case in cases:
        if case["long"] and not full:
            print(f"skipped (needs --full): k={case['k']} n={case['n']} max_edges={case['max_edges']}")
            continue
        args = ["search_kempe_minimality.py", "--k", str(case["k"]), "--n", str(case["n"])]
        if case["max_edges"] is not None:
            args += ["--max-edges", str(case["max_edges"])]
        out = run(args)
        if out is None:
            return 1
        got = json.loads(out.strip().splitlines()[-1])
        for key in keys:
            if got[key] != case["expected"][key]:
                print(f"MISMATCH in {key}: got {got[key]}, expected {case['expected'][key]}")
                return 1
    print("ALL CHECKS PASSED" + ("" if full else " (long minimality searches skipped; use --full)"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
