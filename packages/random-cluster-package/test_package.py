"""Tests: corrupted certificates are rejected, controls behave as documented.

Run:  python -I test_package.py
Each test prints PASS or raises. Temporary files go to a fresh temp directory.
"""
from fractions import Fraction as F
import copy
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent


def module(name):
    spec = importlib.util.spec_from_file_location(name, HERE / f'{name}.py')
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


verify = module('verify')
bernstein = module('bernstein_certificate')
certify = module('certify')

K5 = json.loads((HERE / 'inputs/K5.json').read_text(encoding='utf-8'))
K5_CERT = json.loads((HERE / 'certificates/K5.json').read_text(encoding='utf-8'))
TRIANGLE = {'name': 'triangle', 'vertices': 3, 'edges': [[0, 1], [1, 2], [0, 2]]}


def run_verifier(graph, cert, tmp):
    gi, ci = Path(tmp) / 'graph.json', Path(tmp) / 'cert.json'
    gi.write_text(json.dumps(graph), encoding='utf-8')
    ci.write_text(json.dumps(cert), encoding='utf-8')
    proc = subprocess.run([sys.executable, '-I', str(HERE / 'verify.py'),
                           '--input', str(gi), '--certificate', str(ci)],
                          capture_output=True, text=True)
    return proc.returncode, proc.stdout


def test_shipped_K5_accepted(tmp):
    code, out = run_verifier(K5, K5_CERT, tmp)
    assert code == 0 and 'VERDICT: CERTIFIED' in out, out


def test_one_difference_cell_changed(tmp):
    bad = copy.deepcopy(K5_CERT)
    d = bad['pairs'][17]['certificate']['difference']
    key = next(iter(d))
    d[key] += 1
    code, out = run_verifier(K5, bad, tmp)
    assert code == 1 and 'mismatches=1 ' in out, out


def test_zero_cell_made_negative(tmp):
    bad = copy.deepcopy(K5_CERT)
    d = bad['pairs'][0]['certificate']['difference']
    zero = next(f'{i},{j}' for i in range(21) for j in range(11) if f'{i},{j}' not in d)
    d[zero] = -1
    code, out = run_verifier(K5, bad, tmp)
    assert code == 1, out


def test_left_table_changed(tmp):
    bad = copy.deepcopy(K5_CERT)
    left = bad['pairs'][3]['left']
    key = next(iter(left))
    left[key] -= 1
    code, out = run_verifier(K5, bad, tmp)
    assert code == 1, out


def test_pair_removed(tmp):
    bad = copy.deepcopy(K5_CERT)
    bad['pairs'].pop()
    code, out = run_verifier(K5, bad, tmp)
    assert code == 1, out


def test_certificate_for_other_graph(tmp):
    other = copy.deepcopy(K5)
    other['edges'][0] = [1, 0]
    code, out = run_verifier(other, K5_CERT, tmp)
    assert code == 1, out


def test_negative_coefficient_is_only_uncertified(tmp):
    # (1-2p)^2 >= 0 on [0,1] but its raw degree-2 coefficients are (1, -2, 1).
    square = bernstein.certify_difference({(0,): 1, (2,): 1}, {(1,): 2}, [2])
    assert square['status'] == 'uncertified'
    assert bernstein.evaluate_value({(0,): 1, (1,): -2, (2,): 1}, [2], [F(1, 2)]) == 0


def test_triangle_controls(tmp):
    hz, hm, hj = verify.histograms(3, TRIANGLE['edges'])
    inside = verify.direct_covariance(hz, hm[0], hm[1], hj[0, 1], F(1, 2), F(1))
    outside = verify.direct_covariance(hz, hm[0], hm[1], hj[0, 1], F(2), F(1))
    assert inside == F(-12, 529), inside
    assert outside == F(3, 196), outside      # q > 1: sign really changes


def test_triangle_closed_form(tmp):
    # By hand: C_ef = q^2 (1-q) p^3 (1-p)^2 (q(1-p) + p) for the triangle.
    cert = certify.run(TRIANGLE)
    row = cert['pairs'][0]
    d = {tuple(map(int, k.split(','))): v for k, v in row['certificate']['difference'].items()}
    assert d == {(3, 3): 1, (3, 4): 2, (3, 5): 1, (4, 2): 1, (4, 3): 3, (4, 4): 3, (4, 5): 1}, d
    for p in (F(1, 3), F(1, 2), F(4, 5)):
        for q in (F(1, 4), F(2, 3)):
            closed = q**2 * (1 - q) * p**3 * (1 - p)**2 * (q * (1 - p) + p)
            assert verify.bernstein(d, 6, 6, p, q) == closed
    code, out = run_verifier(TRIANGLE, cert, tmp)
    assert code == 0, out


def test_certify_reproduces_shipped_bytes(tmp):
    for name in ('K5', 'cube'):
        out = Path(tmp) / f'{name}.json'
        subprocess.run([sys.executable, '-I', str(HERE / 'certify.py'), '--input',
                        str(HERE / 'inputs' / f'{name}.json'), '--output', str(out)],
                       check=True, capture_output=True)
        assert out.read_bytes() == (HERE / 'certificates' / f'{name}.json').read_bytes(), name


if __name__ == '__main__':
    tests = [(k, v) for k, v in list(globals().items()) if k.startswith('test_')]
    for name, fn in tests:
        with tempfile.TemporaryDirectory() as tmp:
            fn(tmp)
        print('PASS', name)
    print(f'{len(tests)} tests passed, 0 skipped')
