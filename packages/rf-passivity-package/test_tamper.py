"""Tamper and control tests. Standard library only.

    python -I test_tamper.py --zip 4310lc.zip      # all tests
    python -I test_tamper.py --s2p 4310LC_352_shunt.s2p
    python -I test_tamper.py --download
    python -I test_tamper.py                       # source-file tests are SKIPPED

Skipped tests are reported as skipped and never counted as passed.
"""
from fractions import Fraction as F
from pathlib import Path
import argparse
import contextlib
import hashlib
import importlib.util
import io
import json
import sys
import tempfile

HERE = Path(__file__).resolve().parent


def load(name):
    spec = importlib.util.spec_from_file_location(name, HERE / f'{name}.py')
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


crp = load('check_rf_passivity')
pe = load('phase_erasure')
results = []


def check(name, cond):
    results.append((name, 'PASS' if cond else 'FAIL'))


def skip(name):
    results.append((name, 'SKIPPED'))


def quiet(fn, *a):
    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
        return fn(*a)


def tamper_row(member, old, new):
    """Replace one token inside the 6000 MHz line only."""
    lines = member.split(b'\n')
    idx = [i for i, l in enumerate(lines) if l.split()[:1] == [b'6000']]
    assert len(idx) == 1 and old in lines[idx[0]]
    lines[idx[0]] = lines[idx[0]].replace(old, new, 1)
    return b'\n'.join(lines)


def main():
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group()
    g.add_argument('--download', action='store_true')
    g.add_argument('--zip')
    g.add_argument('--s2p')
    a = ap.parse_args()

    # 1. Package integrity against manifest.json.
    man = json.loads((HERE / 'manifest.json').read_text(encoding='utf-8'))
    ok = all(hashlib.sha256((HERE / p).read_bytes()).hexdigest() == h for p, h in man['sha256'].items())
    check('manifest: every listed file matches its SHA-256', ok)

    # 2. Row-level tests on the quoted excerpt (no source file needed).
    row = crp.read_excerpt()
    base = crp.certify(row)
    check('excerpt: certificate passes on the quoted row', base['passed'])
    for label, k, new in [('S11 magnitude set to 0', 1, '0.000000000'),
                          ('S12 angle shifted by 180 deg', 6, '166.3999344'),
                          ('S22 angle shifted by 180 deg', 8, '88.8017144')]:
        r = list(row); r[k] = new
        c = crp.certify(r)
        check(f'excerpt tamper ({label}): different enclosure', c['power'] != base['power'])
        check(f'excerpt tamper ({label}): certificate no longer passes', not c['passed'])
    ip, _ = crp.reflected_power(['0', '1', '0', '0', '0', '0', '0', '1', '0'])
    check('control: identity matrix gives exactly ||a||^2 = 2', ip == (F(2), F(2)))
    check('phase erasure: exact checks pass on the quoted row', quiet(pe.main, ['--excerpt']) == 0)

    # 3. Source-file tests: hash gate.
    names = ['source: pinned member passes the full checker',
             'source: quoted excerpt equals the verified 6000 MHz row',
             'source tamper (S11 magnitude in 6000 MHz row): hash gate rejects, exit 2',
             'source tamper (appended comment only): hash gate rejects, exit 2',
             'source tamper: bypassing the gate, tampered row gives a different, failing result',
             'phase erasure: passes on the hash-verified member']
    member = None
    try:
        if a.download:
            member = crp.member_from_zip_bytes(crp.download_zip())
        elif a.zip:
            member = crp.member_from_zip_bytes(Path(a.zip).read_bytes())
        elif a.s2p:
            member = Path(a.s2p).read_bytes()
    except OSError as e:
        print('SOURCE NOT AVAILABLE:', e, '- source-file tests will be skipped', file=sys.stderr)
    if member is None:
        for n in names:
            skip(n)
    else:
        try:
            res = crp.run(member)
            check(names[0], res['status'] == 'PASS')
            check(names[1], res['quoted_excerpt_equals_verified_row'] is True)
        except (crp.HashGateError, AssertionError) as e:
            check(names[0], False); check(names[1], False)
            print('source error:', e, file=sys.stderr)
        bad = tamper_row(member, b'0.241181731', b'0.000000000')
        bad2 = member + b'! appended comment\n'
        with tempfile.TemporaryDirectory() as d:
            p1, p2 = Path(d) / 'bad.s2p', Path(d) / 'bad2.s2p'
            p1.write_bytes(bad); p2.write_bytes(bad2)
            check(names[2], quiet(crp.main, ['--s2p', str(p1)]) == 2)
            check(names[3], quiet(crp.main, ['--s2p', str(p2)]) == 2)
            r_bad = crp.witness_row(crp.parse(bad))
            c_bad = crp.certify(r_bad)
            check(names[4], c_bad['power'] != base['power'] and not c_bad['passed'])
            p0 = Path(d) / 'good.s2p'
            p0.write_bytes(member)
            check(names[5], quiet(pe.main, ['--s2p', str(p0)]) == 0)

    for n, s in results:
        print(f'{s:8} {n}')
    npass = sum(s == 'PASS' for _, s in results)
    nfail = sum(s == 'FAIL' for _, s in results)
    nskip = sum(s == 'SKIPPED' for _, s in results)
    print(f'{npass} passed, {nfail} failed, {nskip} skipped')
    return 1 if nfail else 0


if __name__ == '__main__':
    sys.exit(main())
