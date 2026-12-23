# Passivity obstruction for the 4310LC-352 shunt S-parameters: reproduction package

This package checks one inequality about a published two-port S-parameter file.

At the reported 6000 MHz point of `4310LC_352_shunt.s2p`, with the incident
power-wave vector a = (1, i), the reflected power satisfies

    2.662885290452654295537804271109378500138614474 <= ||S a||^2
                                                   <= 2.662885290452654295537804271109378500138614475

while ||a||^2 = 2. Since 2 * (23/20)^2 = 2.645, it follows that ||S a|| / ||a|| > 23/20,
and every passive two-port response P (any order, stable or not, rational or
not, reciprocal or not) has ||S - P||_2 > 3/20 = 0.15 at that frequency. The
full argument is in the accompanying research note (`rf-passivity.html`).

The result concerns the published nominal numbers. It is not a claim that the
physical component is active, and no measurement-uncertainty model is used.

## The data file is not included

The manufacturer's archive and its members are not redistributed here: no
licence permitting redistribution was found. Obtain the archive from the
manufacturer. The location recorded when the result was produced
(retrieved 2026-12-10) is

    https://www.coilcraft.com/getmedia/6e780bf9-000c-4fa6-b883-13c59fc181e6/4310lc.zip

linked from the product page
https://www.coilcraft.com/en-us/products/rf/conical-broadband/0-6-ghz/4310lc/ .

Pinned identities:

| Object | Bytes | SHA-256 |
|---|---:|---|
| member `4310LC_352_shunt.s2p` (enforced) | 18,236 | `d737d25f9a50ec0265a9a54dd8ed144d2a58dff57d28e9ad58057eb7c5f87587` |
| archive `4310lc.zip` (reported only) | 153,032 | `b65de21430a016134cccb63e213cdcad00e7cf413ca6f7c5a2666402148e301c` |

The checkers refuse to compute on any member whose SHA-256 differs (exit
code 2, "HASH GATE FAILED"). The archive hash is only reported, because a
repackaged archive may still contain the identical member. If the
manufacturer changes or removes the file, the certificate cannot be rerun
against the source; the quoted row below still allows the arithmetic to be
checked.

`data/row-6000MHz.txt` contains the single 6000 MHz data row (nine numbers),
quoted with attribution to Coilcraft, Inc., because the theorem cannot be
stated without it. Using it alone does not verify where the numbers came
from.

## Commands

Python 3.10 or later, standard library only. Run from any directory; `-I`
(isolated mode) is recommended.

    python -I check_rf_passivity.py --download            # fetch, verify hash, certify
    python -I check_rf_passivity.py --zip PATH/4310lc.zip # local archive
    python -I check_rf_passivity.py --s2p PATH/4310LC_352_shunt.s2p
    python -I check_rf_passivity.py --excerpt             # quoted row only (unverified source)

    python -I phase_erasure.py --zip PATH/4310lc.zip      # or --s2p / --download / --excerpt
    python -I test_tamper.py   --zip PATH/4310lc.zip      # or --s2p / --download; none => skips

Exit codes: 0 pass; 1 a certificate assertion failed; 2 hash gate failed;
3 source not available (for example the download was refused; download the
archive by hand and use `--zip`). `--download` reads the archive into memory and opens only the member
`4310LC_352_shunt.s2p`; `--save-zip FILE` additionally keeps a copy.
`--json FILE` writes the result object to a file.

Expected: `check_rf_passivity.py` prints a JSON object with
`"status": "PASS"` and the enclosure above, and exits 0. Runtime is about
one second. `recorded-run.txt` is the output of one such run from a fresh
copy of this package; it is a record, not a substitute for rerunning.

## What the checker does

1. Verifies the member's SHA-256 and length; parses the file and checks,
   rather than assumes, the legacy Touchstone conventions: exactly one option
   line `# MHz S MA R 50`, no version-2 keyword lines, nine tokens per data
   row, the column header order S11, S21, S12, S22, 115 strictly increasing
   frequencies from 1 to 6000 MHz, non-negative magnitudes.
2. Reads each token as an exact rational number (`fractions.Fraction`).
3. Encloses pi by Machin's formula pi = 16 atan(1/5) - 4 atan(1/239), using
   45 and 16 terms of the alternating arctangent series; consecutive partial
   sums bracket the value. Machin's identity itself is checked exactly by the
   tangent addition formula.
4. Encloses cos and sin of pi*theta/180 by Taylor polynomials of degree 88 and
   89 about 0, evaluated at the rational midpoint of the angle interval, with
   Lagrange remainder |c|^(D+1)/(D+1)! (all derivatives are bounded by 1)
   plus the angle-interval radius (sin and cos are 1-Lipschitz).
5. Propagates closed intervals with exact rational endpoints to
   b = S a = (S11 + i S12, S21 + i S22) and to ||b||^2, checks that the
   enclosure is narrower than 1e-40, and asserts the strict rational
   inequality ||b||^2 > 529/200. No square root, no floating point.
6. Controls: the identity matrix gives exactly 2 by the same routine; exact
   single-port powers ||S e_j||^2 = |S1j|^2 + |S2j|^2 over all 115 rows stay
   below 1.01^2, so tests that drive one port at a time cannot reach the
   conclusion; the quoted excerpt equals the verified row.

The one floating-point number in the output, the largest singular value at
6000 MHz (about 1.16870), is labelled as an uncertified diagnostic and is not
used in any assertion.

`phase_erasure.py` builds T = [[m11, m12], [m21, -m22]] and
U = [[m11, m12], [m21, m22]] from the four reported magnitudes and proves with
exact fractions that T is a strict contraction (I - T^T T positive definite)
and U is not, although both have exactly the reported magnitudes and
single-port powers.

`test_tamper.py` checks the manifest, shows that modified rows (a magnitude
set to zero, an angle shifted by 180 degrees) change the enclosure and make
the certificate fail, and, given the source, that a modified 6000 MHz token
or a merely appended comment line is rejected by the hash gate with exit 2.
Tests needing the source are reported as SKIPPED when no source is given.

## Files

- `check_rf_passivity.py`: the certificate (standard library only).
- `phase_erasure.py`: the exact phase-erasure counterexample.
- `test_tamper.py`: manifest, tamper and control tests.
- `data/row-6000MHz.txt`: quoted 6000 MHz row with attribution.
- `recorded-run.txt`: output of one recorded run.
- `manifest.json`: SHA-256 of every other file in the package.

## Conventions

Power waves with real positive reference R = 50 ohm at both ports:
a = (V + R I) / (2 sqrt R), b = (V - R I) / (2 sqrt R), with V, I RMS phasors
and I flowing into the port; b = S a, so S_ij maps the incident wave at port j
to the reflected wave at port i (Kurokawa 1965; Touchstone 2.1). The matrix
operator 2-norm is used throughout.
