#!/usr/bin/env python3
"""Tamper test: altered files must be rejected.

Copies the package to a temporary directory three times and checks that
  1. flipping one byte of data/tsp8_trap.json makes verify.py fail at the
     manifest stage;
  2. changing one distance (D[2][6] = D[6][2] = 31, which breaks the
     triangle inequality) makes verify_tsp_trap.py fail even when called
     directly, i.e. without the manifest;
  3. recolouring vertex 4 of the Kempe witness from 1 to 2 makes
     verify_kempe_witness.py fail when called directly.
Standard library only. Usage: python -I tamper_test.py
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))


def fresh_copy(tmp, name):
    dst = os.path.join(tmp, name)
    shutil.copytree(HERE, dst, ignore=shutil.ignore_patterns("__pycache__"))
    return dst


def run(pkg, script):
    p = subprocess.run([sys.executable, "-I", os.path.join(pkg, script)],
                       cwd=pkg, capture_output=True, text=True)
    return p.returncode, p.stdout + p.stderr


def main():
    ok = True
    with tempfile.TemporaryDirectory() as tmp:
        # 1. byte flip -> manifest failure
        pkg = fresh_copy(tmp, "t1")
        path = os.path.join(pkg, "data", "tsp8_trap.json")
        with open(path, "rb") as f:
            b = bytearray(f.read())
        i = b.index(b"20, 20")
        b[i + 1] = ord("1")  # 20 -> 21 in one entry only
        with open(path, "wb") as f:
            f.write(b)
        code, out = run(pkg, "verify.py")
        good = code != 0 and "MANIFEST FAILED" in out and "hash mismatch data/tsp8_trap.json" in out
        print(f"1. one-byte change to data/tsp8_trap.json rejected by manifest: {good}")
        ok &= good

        # 2. semantic change, verifier run directly
        pkg = fresh_copy(tmp, "t2")
        path = os.path.join(pkg, "data", "tsp8_trap.json")
        with open(path, encoding="utf-8") as f:
            W = json.load(f)
        W["distance"][2][6] = W["distance"][6][2] = 31
        with open(path, "w", encoding="utf-8") as f:
            json.dump(W, f)
        code, out = run(pkg, "verify_tsp_trap.py")
        good = code != 0 and "AssertionError" in out
        print(f"2. non-metric distance rejected by verify_tsp_trap.py: {good}")
        ok &= good

        # 3. Kempe witness altered, verifier run directly
        pkg = fresh_copy(tmp, "t3")
        path = os.path.join(pkg, "data", "kempe_witness_k3.json")
        with open(path, encoding="utf-8") as f:
            W = json.load(f)
        W["colouring"][4] = 2
        with open(path, "w", encoding="utf-8") as f:
            json.dump(W, f)
        code, out = run(pkg, "verify_kempe_witness.py")
        good = code != 0 and "AssertionError" in out
        print(f"3. altered colouring rejected by verify_kempe_witness.py: {good}")
        ok &= good
    print("TAMPER TEST PASSED" if ok else "TAMPER TEST FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
