"""Phase-erasure counterexample at the 6000 MHz row (exact rational arithmetic).

From the four reported magnitudes m11, m21, m12, m22 alone, build

    T = [[m11,  m12],        U = [[m11, m12],
         [m21, -m22]]             [m21, m22]]

Both have exactly the reported entry magnitudes, hence the same single-port
powers ||M e_j||^2 as the reported matrix S. The script proves, with exact
Fractions and no tolerance:

  * I - T^T T is positive definite (positive diagonal and determinant), so T
    is a strict contraction: a passive (constant, degree-0) response;
  * I - U^T U has negative determinant, so U is not a contraction;
  * ||T(1,i)||^2 = ||U(1,i)||^2 < 2, so the single probe a=(1,i) cannot by
    itself classify passivity (it is a one-sided test).

Hence no test that sees only magnitudes or single-port powers can detect
the certified obstruction for S, which lives in the relative phases.

Usage (same source options as check_rf_passivity.py):
    python -I phase_erasure.py --zip 4310lc.zip
    python -I phase_erasure.py --s2p 4310LC_352_shunt.s2p
    python -I phase_erasure.py --download
    python -I phase_erasure.py --excerpt     # quoted row, source unverified
"""
from fractions import Fraction as F
from pathlib import Path
import argparse
import importlib.util
import json
import sys

_spec = importlib.util.spec_from_file_location(
    'check_rf_passivity', Path(__file__).resolve().parent / 'check_rf_passivity.py')
crp = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(crp)

EXPECTED = {
    'det_I_minus_TtT': F('424587540940052726931451637403521/62500000000000000000000000000000000'),
    'det_I_minus_UtU': F('-12768335096873452459006911857842471/62500000000000000000000000000000000'),
    'power_T_1_i': F('916336394225740461/500000000000000000'),
}


def gram_complement(M):
    """I - M^T M for a real 2x2 matrix M."""
    return [[F(i == j) - sum(M[k][i] * M[k][j] for k in range(2)) for j in range(2)] for i in range(2)]


def det(G):
    return G[0][0] * G[1][1] - G[0][1] * G[1][0]


def analyse(row):
    m11, m21, m12, m22 = (F(row[j]) for j in (1, 3, 5, 7))
    assert all(0 < m < 1 for m in (m11, m21, m12, m22))
    T = [[m11, m12], [m21, -m22]]
    U = [[m11, m12], [m21, m22]]
    for M in (T, U):
        assert [abs(M[0][0]), abs(M[1][0]), abs(M[0][1]), abs(M[1][1])] == [m11, m21, m12, m22]
    col = lambda M: [M[0][j] ** 2 + M[1][j] ** 2 for j in range(2)]
    reported_cols = [m11 ** 2 + m21 ** 2, m12 ** 2 + m22 ** 2]
    assert col(T) == col(U) == reported_cols
    GT, GU = gram_complement(T), gram_complement(U)
    dT, dU = det(GT), det(GU)
    # Sylvester: a symmetric 2x2 matrix is positive definite iff G11 > 0 and det > 0.
    assert GT[0][1] == GT[1][0] and GT[0][0] > 0 and dT > 0
    assert dU < 0
    # For real M and a = (1, i): ||M a||^2 = sum of the squares of all entries.
    pT = sum(x * x for r in T for x in r)
    pU = sum(x * x for r in U for x in r)
    assert pT == pU < 2
    assert dT == EXPECTED['det_I_minus_TtT']
    assert dU == EXPECTED['det_I_minus_UtU']
    assert pT == EXPECTED['power_T_1_i']
    s = lambda M: [[str(x) for x in r] for r in M]
    return {
        'status': 'PASS',
        'row': row,
        'T': s(T), 'U': s(U),
        'I_minus_TtT': s(GT), 'det_I_minus_TtT': str(dT),
        'T_is_strict_contraction': True,
        'I_minus_UtU': s(GU), 'det_I_minus_UtU': str(dU),
        'U_is_contraction': False,
        'single_port_powers_S_T_U_identical': [str(v) for v in reported_cols],
        'power_T(1,i)=power_U(1,i)': str(pT),
        'one_probe_is_not_a_complete_passivity_test': True,
    }


def main(argv=None):
    ap = argparse.ArgumentParser(description='Phase-erasure counterexample (exact).')
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument('--download', action='store_true')
    g.add_argument('--zip')
    g.add_argument('--s2p')
    g.add_argument('--excerpt', action='store_true')
    a = ap.parse_args(argv)
    try:
        if a.excerpt:
            row, src = crp.read_excerpt(), 'quoted excerpt (source identity NOT verified)'
        else:
            if a.download:
                member = crp.member_from_zip_bytes(crp.download_zip())
            elif a.zip:
                member = crp.member_from_zip_bytes(Path(a.zip).read_bytes())
            else:
                member = Path(a.s2p).read_bytes()
            crp.gate(member)
            row, src = crp.witness_row(crp.parse(member)), 'hash-verified source member'
        result = analyse(row)
    except crp.HashGateError as e:
        print('HASH GATE FAILED:', e, file=sys.stderr)
        return 2
    except AssertionError as e:
        print('CHECK FAILED:', e, file=sys.stderr)
        return 1
    except OSError as e:
        print('SOURCE NOT AVAILABLE:', e, file=sys.stderr)
        return 3
    result['source'] = src
    print(json.dumps(result, indent=2))
    return 0


if __name__ == '__main__':
    sys.exit(main())
