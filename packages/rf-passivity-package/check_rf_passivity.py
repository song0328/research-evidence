"""Certified passivity obstruction for the Coilcraft 4310LC-352 shunt two-port data.

Standard library only. Run with an isolated interpreter, for example

    python -I check_rf_passivity.py --download
    python -I check_rf_passivity.py --zip path/to/4310lc.zip
    python -I check_rf_passivity.py --s2p path/to/4310LC_352_shunt.s2p
    python -I check_rf_passivity.py --excerpt   # quoted row only, unverified

The manufacturer's file is NOT shipped with this package. Whatever route is
used, the bytes of the member 4310LC_352_shunt.s2p must have the SHA-256
recorded below; otherwise the script stops before any computation (exit 2).

What is certified (exit 0 only if every assertion holds):
  * at the reported 6000 MHz row and the incident wave a = (1, i),
    ||S a||^2 lies in an explicit rational interval of width < 1e-40,
    and its lower end exceeds 2*(23/20)^2;
  * hence ||S a||/||a|| > 23/20 and every contraction P has ||S - P||_2 > 3/20.

All deciding arithmetic uses fractions.Fraction. pi is enclosed by Machin's
formula with alternating-series tail bounds; sin and cos are enclosed by
Taylor polynomials with Lagrange remainder bounds. No floating-point value
enters any assertion; the single floating-point quantity reported
(largest singular value) is labelled as a diagnostic only.
"""
from fractions import Fraction as F
from math import factorial
import argparse
import cmath
import hashlib
import io
import json
import sys
import urllib.request
import zipfile
from pathlib import Path

MEMBER = '4310LC_352_shunt.s2p'
MEMBER_SHA256 = 'd737d25f9a50ec0265a9a54dd8ed144d2a58dff57d28e9ad58057eb7c5f87587'
MEMBER_LENGTH = 18236
ZIP_URL = 'https://www.coilcraft.com/getmedia/6e780bf9-000c-4fa6-b883-13c59fc181e6/4310lc.zip'
ZIP_SHA256_RECORDED = 'b65de21430a016134cccb63e213cdcad00e7cf413ca6f7c5a2666402148e301c'
WITNESS_MHZ = 6000
EXCERPT = Path(__file__).resolve().parent / 'data' / 'row-6000MHz.txt'
GAIN = F(23, 20)          # certified lower bound for ||S a|| / ||a||
REQUIRED_ERROR = F(1, 100)


class HashGateError(Exception):
    """Raised when the supplied bytes are not the pinned source member."""


def sha256(data):
    return hashlib.sha256(data).hexdigest()


# --------------------------------------------------------------------------
# Obtaining the pinned source bytes
# --------------------------------------------------------------------------

def member_from_zip_bytes(zbytes):
    with zipfile.ZipFile(io.BytesIO(zbytes)) as z:
        names = [n for n in z.namelist() if n.rsplit('/', 1)[-1] == MEMBER]
        if len(names) != 1:
            raise HashGateError(f'expected exactly one member named {MEMBER}, found {len(names)}')
        # Only this member is read; no other member of the archive is opened.
        return z.read(names[0])


def download_zip(url=ZIP_URL, timeout=60):
    req = urllib.request.Request(url, headers={'User-Agent': 'rf-passivity-checker/1'})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def gate(member_bytes):
    """Hash gate: refuse anything other than the pinned member bytes."""
    digest = sha256(member_bytes)
    if digest != MEMBER_SHA256:
        raise HashGateError(f'SHA-256 of supplied {MEMBER} is {digest}; expected {MEMBER_SHA256}')
    assert len(member_bytes) == MEMBER_LENGTH
    return member_bytes


# --------------------------------------------------------------------------
# Parsing (legacy Touchstone, verified rather than assumed)
# --------------------------------------------------------------------------

def parse(member_bytes):
    lines = member_bytes.decode('ascii').splitlines()
    rows, options = [], []
    for line in lines:
        content = line.split('!', 1)[0].strip()
        if not content:
            continue
        if content.startswith('#'):
            options.append(content.split())
            continue
        # No Touchstone 2.x keyword may override the legacy conventions.
        assert not content.startswith('['), 'unexpected keyword line'
        tokens = content.split()
        assert len(tokens) == 9, tokens
        rows.append(tokens)
    assert options == [['#', 'MHz', 'S', 'MA', 'R', '50']], options
    # The file's own column header names the legacy order S11, S21, S12, S22.
    header = [l for l in lines if 'MagS11' in l]
    assert len(header) == 1
    h = header[0]
    assert h.index('MagS11') < h.index('MagS21') < h.index('MagS12') < h.index('MagS22')
    assert len(rows) == 115
    freqs = [F(r[0]) for r in rows]
    assert all(x < y for x, y in zip(freqs, freqs[1:]))
    assert freqs[0] == 1 and freqs[-1] == 6000
    assert all(F(r[j]) >= 0 for r in rows for j in (1, 3, 5, 7))
    return rows


def read_excerpt(path=EXCERPT):
    rows = [l.split() for l in path.read_text(encoding='ascii').splitlines()
            if l.strip() and not l.lstrip().startswith('!')]
    assert len(rows) == 1 and len(rows[0]) == 9 and F(rows[0][0]) == WITNESS_MHZ
    return rows[0]


def witness_row(rows):
    sel = [r for r in rows if F(r[0]) == WITNESS_MHZ]
    assert len(sel) == 1
    return sel[0]


# --------------------------------------------------------------------------
# Closed intervals with exact rational endpoints
# --------------------------------------------------------------------------

def add(x, y): return (x[0] + y[0], x[1] + y[1])
def neg(x): return (-x[1], -x[0])
def sub(x, y): return add(x, neg(y))
def mul(x, y):
    p = [a * b for a in x for b in y]
    return (min(p), max(p))
def scale(x, q): return mul(x, (F(q), F(q)))
def square(x):
    lo, hi = x
    m = max(lo * lo, hi * hi)
    return (F(0) if lo <= 0 <= hi else min(lo * lo, hi * hi), m)


def atan_inv(k, n):
    """Enclose atan(1/k), k > 1, by n terms of its alternating series.

    The terms 1/((2j+1) k^(2j+1)) strictly decrease, so the true value lies
    between consecutive partial sums S_n and S_n + t_n.
    """
    s = sum((F((-1) ** j, (2 * j + 1) * k ** (2 * j + 1)) for j in range(n)), F(0))
    t = F((-1) ** n, (2 * n + 1) * k ** (2 * n + 1))
    return (min(s, s + t), max(s, s + t))


def pi_interval():
    # Machin: pi/4 = 4 atan(1/5) - atan(1/239). Checked exactly via the
    # tangent addition formula: tan(4 atan(1/5) - atan(1/239)) = 1, and both
    # angles lie in (0, pi/2), so the difference is pi/4.
    t = F(1, 5)
    t2 = 2 * t / (1 - t * t)
    t4 = 2 * t2 / (1 - t2 * t2)
    assert (t4 - F(1, 239)) / (1 + t4 * F(1, 239)) == 1
    pi = add(scale(atan_inv(5, 45), 16), scale(atan_inv(239, 16), -4))
    assert F(314159, 100000) < pi[0] <= pi[1] < F(314160, 100000)
    assert pi[1] - pi[0] < F(1, 10 ** 60)
    return pi


PI = pi_interval()
TERMS = 45  # sine degree 89, cosine degree 88


def trig(degrees, cosine):
    """Enclose cos or sin of (pi * degrees / 180) for a rational `degrees`.

    Let x be the interval pi_interval * d/180 (d reduced to [-180, 180)), with
    midpoint c and radius r. With Taylor polynomial p of degree D about 0,
    Lagrange's theorem and |all derivatives| <= 1 give |f(c) - p(c)| <=
    |c|^(D+1)/(D+1)!. Since sin and cos are 1-Lipschitz, every y in x has
    |f(y) - f(c)| <= r. So f(true angle) lies in p(c) +- (remainder + r).
    """
    d = (F(degrees) + 180) % 360 - 180
    x = scale(PI, d / 180)
    c = (x[0] + x[1]) / 2
    r = (x[1] - x[0]) / 2
    parity = 0 if cosine else 1
    p = sum((F((-1) ** k, factorial(2 * k + parity)) * c ** (2 * k + parity) for k in range(TERMS)), F(0))
    degree = 2 * (TERMS - 1) + parity
    err = abs(c) ** (degree + 1) / factorial(degree + 1) + r
    return (p - err, p + err)


def complex_ma(mag, deg):
    """(Re, Im) enclosure of mag * exp(i pi deg / 180)."""
    m = F(mag)
    return (scale(trig(deg, True), m), scale(trig(deg, False), m))


def cadd(x, y): return (add(x[0], y[0]), add(x[1], y[1]))
def times_i(x): return (neg(x[1]), x[0])
def cnorm2(x): return add(square(x[0]), square(x[1]))


def reflected_power(row):
    """Enclose ||S a||^2 for a = (1, i), S = [[S11, S12], [S21, S22]].

    Row order is S11, S21, S12, S22 (legacy Touchstone). b = S a gives
    b1 = S11 + i S12 and b2 = S21 + i S22.
    """
    s11, s21, s12, s22 = (complex_ma(row[j], row[j + 1]) for j in (1, 3, 5, 7))
    b1 = cadd(s11, times_i(s12))
    b2 = cadd(s21, times_i(s22))
    return add(cnorm2(b1), cnorm2(b2)), (b1, b2)


# --------------------------------------------------------------------------
# Output helpers
# --------------------------------------------------------------------------

def outward(x, places=45):
    """Round an interval outward to `places` decimals (strings)."""
    lo, hi = x
    s = 10 ** places
    a = (lo.numerator * s) // lo.denominator
    b = -((-hi.numerator * s) // hi.denominator)
    def dec(n):
        sign = '-' if n < 0 else ''
        n = abs(n)
        return f'{sign}{n // s}.{n % s:0{places}d}'
    return [dec(a), dec(b)]


def float_sigma_max(row):
    """Floating-point largest singular value at the row. DIAGNOSTIC ONLY."""
    def z(m, d): return float(m) * cmath.exp(1j * cmath.pi * float(d) / 180)
    s11, s21, s12, s22 = (z(row[j], row[j + 1]) for j in (1, 3, 5, 7))
    # Gram matrix G = S^H S; sigma_max^2 = largest eigenvalue of G.
    g11 = abs(s11) ** 2 + abs(s21) ** 2
    g22 = abs(s12) ** 2 + abs(s22) ** 2
    g12 = s11.conjugate() * s12 + s21.conjugate() * s22
    tr, det = g11 + g22, g11 * g22 - abs(g12) ** 2
    return ((tr + (tr * tr - 4 * det) ** 0.5) / 2) ** 0.5


# --------------------------------------------------------------------------
# The certificate
# --------------------------------------------------------------------------

def certify(row):
    """Return a result dict; raises AssertionError if the inequality fails."""
    power, (b1, b2) = reflected_power(row)
    width = power[1] - power[0]
    assert width < F(1, 10 ** 40), 'enclosure too wide'
    passed = power[0] > 2 * GAIN ** 2
    return dict(power=power, b=(b1, b2), width=width, passed=passed)


def single_port_powers(rows):
    """Exact ||S e_j||^2 = sum of squared magnitudes in column j (no phase)."""
    out = []
    for r in rows:
        m11, m21, m12, m22 = (F(r[j]) for j in (1, 3, 5, 7))
        out.append((m11 ** 2 + m21 ** 2, m12 ** 2 + m22 ** 2))
    return out


def run(member_bytes, zip_sha=None, source='local'):
    gate(member_bytes)
    rows = parse(member_bytes)
    row = witness_row(rows)
    cert = certify(row)
    assert cert['passed'], 'certified lower bound does not exceed 2*(23/20)^2'
    assert GAIN - 1 > REQUIRED_ERROR

    # Identity control: the same routine gives exactly 2 for S = I.
    ident = ['0', '1', '0', '0', '0', '0', '0', '1', '0']
    ip, _ = reflected_power(ident)
    assert ip == (F(2), F(2))
    assert cert['power'][0] > ip[1]

    sp = single_port_powers(rows)
    witness_sp = sp[rows.index(row)]
    assert all(v < 1 for v in witness_sp)
    assert all(F(row[j]) < 1 for j in (1, 3, 5, 7))
    maxima = []
    for j in range(2):
        k = max(range(len(rows)), key=lambda i: sp[i][j])
        maxima.append(dict(port=j + 1, frequency_MHz=rows[k][0], power_exact=str(sp[k][j]),
                           power_decimal=outward((sp[k][j],) * 2, 20)[0],
                           rows_above_one=sum(p[j] > 1 for p in sp)))
    best_single = max(max(p) for p in sp)
    assert best_single < (1 + REQUIRED_ERROR) ** 2

    # The quoted excerpt shipped with the package must equal the verified row.
    excerpt_matches = read_excerpt() == row if EXCERPT.exists() else None
    assert excerpt_matches in (True, None)

    p = cert['power']
    return {
        'status': 'PASS',
        'statement': ('||S a||^2 > 2*(23/20)^2 for a=(1,i) at 6000 MHz; hence every passive '
                      'response P has ||S - P||_2 > 3/20 at that frequency'),
        'source': source,
        'member': MEMBER,
        'member_sha256': MEMBER_SHA256,
        'zip_sha256': zip_sha,
        'zip_sha256_matches_recorded': (zip_sha == ZIP_SHA256_RECORDED) if zip_sha else None,
        'rows_parsed': len(rows),
        'witness_row': row,
        'incident': ['1', 'i'],
        'incident_power': '2',
        'pi_enclosure': outward(PI, 50),
        'reflected_wave': [dict(real=outward(b[0]), imag=outward(b[1])) for b in cert['b']],
        'reflected_power': outward(p),
        'power_ratio': outward(scale(p, F(1, 2))),
        'threshold_2_times_(23/20)^2': '529/200 = 2.645',
        'certified_gain_lower_bound': '23/20',
        'certified_error_lower_bound_for_every_passive_model': '3/20',
        'enclosure_width_below': '1e-40',
        'identity_control_power': outward(ip, 6),
        'witness_single_port_powers_exact': [str(v) for v in witness_sp],
        'all_rows_single_port_maxima': maxima,
        'single_port_tests_cannot_reach_0.01': True,
        'quoted_excerpt_equals_verified_row': excerpt_matches,
        'diagnostic_float_sigma_max_at_6000MHz_NOT_CERTIFIED': float_sigma_max(row),
        'python': sys.version.split()[0],
    }


def run_excerpt():
    """Certificate on the quoted row only. Source identity is NOT verified."""
    row = read_excerpt()
    cert = certify(row)
    assert cert['passed']
    return {
        'status': 'PASS (excerpt only: source identity NOT verified)',
        'source': 'quoted excerpt data/row-6000MHz.txt',
        'witness_row': row,
        'incident': ['1', 'i'],
        'reflected_wave': [dict(real=outward(b[0]), imag=outward(b[1])) for b in cert['b']],
        'reflected_power': outward(cert['power']),
        'certified_gain_lower_bound': '23/20',
        'certified_error_lower_bound_for_every_passive_model': '3/20',
        'python': sys.version.split()[0],
    }


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument('--download', action='store_true', help=f'fetch {ZIP_URL}')
    g.add_argument('--zip', help='local copy of the manufacturer ZIP (4310lc.zip)')
    g.add_argument('--s2p', help=f'local copy of {MEMBER}')
    g.add_argument('--excerpt', action='store_true',
                   help='use only the quoted 6000 MHz row in data/ (no source verification)')
    ap.add_argument('--save-zip', help='with --download: also write the fetched ZIP here')
    ap.add_argument('--json', help='write the result JSON to this path')
    a = ap.parse_args(argv)
    zip_sha = None
    try:
        if a.excerpt:
            result = run_excerpt()
            print(json.dumps(result, indent=2))
            print('PASS on the quoted row; run with --download, --zip or --s2p to verify the source.',
                  file=sys.stderr)
            return 0
        if a.download:
            zb = download_zip()
            zip_sha = sha256(zb)
            if a.save_zip:
                with open(a.save_zip, 'wb') as f:
                    f.write(zb)
            member, source = member_from_zip_bytes(zb), 'download:' + ZIP_URL
        elif a.zip:
            with open(a.zip, 'rb') as f:
                zb = f.read()
            zip_sha = sha256(zb)
            member, source = member_from_zip_bytes(zb), 'local zip'
        else:
            with open(a.s2p, 'rb') as f:
                member, source = f.read(), 'local s2p'
        result = run(member, zip_sha, source)
    except HashGateError as e:
        print('HASH GATE FAILED:', e, file=sys.stderr)
        print('No computation was performed on unverified bytes.', file=sys.stderr)
        return 2
    except OSError as e:  # includes urllib.error.URLError / HTTPError
        print('SOURCE NOT AVAILABLE:', e, file=sys.stderr)
        print('Download the archive manually and pass it with --zip or --s2p.', file=sys.stderr)
        return 3
    except AssertionError as e:
        print('CERTIFICATE FAILED:', e, file=sys.stderr)
        return 1
    text = json.dumps(result, indent=2)
    print(text)
    if a.json:
        with open(a.json, 'w', encoding='utf-8') as f:
            f.write(text + '\n')
    print(f"PASS: ||S(1,i)||^2 in [{result['reflected_power'][0][:34]}..., "
          f"{result['reflected_power'][1][:34]}...] > 2.645 = 2*(23/20)^2", file=sys.stderr)
    return 0


if __name__ == '__main__':
    sys.exit(main())
