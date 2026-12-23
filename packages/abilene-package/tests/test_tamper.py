"""Tamper tests: the verifier must accept the shipped certificates and reject altered ones.

Usage:  python -I tests/test_tamper.py

Each test copies the package (including the fetched data files) into a fresh
temporary directory, alters one certificate there, and runs verify.py on the
copy.  The shipped files are never modified.  Requires data/ to be populated
(python -I fetch_data.py); otherwise every test fails with a clear message.
"""
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from fractions import Fraction
from pathlib import Path

PKG = Path(__file__).resolve().parent.parent


def run_verify(root, *args):
    proc = subprocess.run([sys.executable, "-I", str(root / "verify.py"), *args],
                          capture_output=True, text=True, timeout=600)
    return proc.returncode, proc.stdout + proc.stderr


class TamperTests(unittest.TestCase):
    def setUp(self):
        for f in ("Abilene.graphml", "case14.m"):
            self.assertTrue((PKG / "data" / f).is_file(), f"data/{f} missing: run python -I fetch_data.py first")
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name) / "abilene-package"
        shutil.copytree(PKG, self.root, ignore=shutil.ignore_patterns("__pycache__", "regenerated-certificates"))

    def tearDown(self):
        self.tmp.cleanup()

    def edit(self, name, change):
        p = self.root / "certificates" / name
        doc = json.loads(p.read_text(encoding="utf-8"))
        change(doc)
        p.write_text(json.dumps(doc, indent=1) + "\n", encoding="utf-8")

    def assertRejected(self, needle, *args):
        code, out = run_verify(self.root, *args)
        self.assertNotEqual(code, 0, out)
        self.assertIn("VERIFICATION FAILED", out)
        self.assertIn(needle, out)

    def test_untouched_copy_passes(self):
        code, out = run_verify(self.root)
        self.assertEqual(code, 0, out)
        self.assertIn("ALL CHECKS PASSED", out)

    def test_any_byte_change_is_caught_by_manifest(self):
        p = self.root / "certificates" / "abilene_fixed.json"
        p.write_bytes(p.read_bytes().replace(b'"determinant": "2"', b'"determinant": "3"', 1))
        self.assertRejected("manifest hash mismatch")

    def test_inverse_entry_changed(self):
        def change(doc):
            doc["recovery"][0]["inverse"][0][0] = str(Fraction(doc["recovery"][0]["inverse"][0][0]) + 1)
        self.edit("abilene_fixed.json", change)
        self.assertRejected("B * inverse is not the identity", "--no-manifest")

    def test_fixed_witness_not_in_kernel(self):
        def change(doc):
            z = doc["nullspace_witnesses"][0]["z"]
            z[0] += 1
        self.edit("abilene_fixed.json", change)
        self.assertRejected("is not in the kernel", "--no-manifest")

    def test_fixed_witness_removed(self):
        self.edit("abilene_fixed.json", lambda doc: doc["nullspace_witnesses"].pop())
        self.assertRejected("does not cover exactly", "--no-manifest")

    def test_extra_optimum_claimed(self):
        def change(doc):
            doc["optimal_sets"].append(doc["nullspace_witnesses"][-1]["monitors"])
        self.edit("abilene_fixed.json", change)
        self.assertRejected("optimal sets differ", "--no-manifest")

    def test_programmable_path_not_in_graph(self):
        def change(doc):
            doc["basis_paths"][0] = ["n0", "n9"]  # Seattle and Washington DC are not adjacent
        self.edit("abilene_programmable.json", change)
        self.assertRejected("is not a simple path", "--no-manifest")

    def test_programmable_determinant_changed(self):
        self.edit("abilene_programmable.json", lambda doc: doc.__setitem__("determinant", "64"))
        self.assertRejected("determinant mismatch", "--no-manifest")

    def test_ieee_witness_zeroed(self):
        def change(doc):
            doc["nullspace_witnesses"][5]["z"] = [0] * 13
        self.edit("ieee14.json", change)
        self.assertRejected("not a nonzero integer vector", "--no-manifest")

    def test_ieee_inverse_entry_changed(self):
        def change(doc):
            doc["recovery"][1]["inverse"][3][4] = str(Fraction(doc["recovery"][1]["inverse"][3][4]) + Fraction(1, 7))
        self.edit("ieee14.json", change)
        self.assertRejected("not the identity", "--no-manifest")

    def test_raw_data_changed(self):
        p = self.root / "data" / "case14.m"
        p.write_bytes(p.read_bytes().replace(b"0.17615", b"0.17616"))
        self.assertRejected("does not match the pinned SHA-256", "--no-manifest")


if __name__ == "__main__":
    unittest.main(verbosity=2)
