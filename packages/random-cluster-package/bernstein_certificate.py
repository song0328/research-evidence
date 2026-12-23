"""Sufficient sign certificates from raw Bernstein count tables.

A polynomial written as

    sum_{i,j} c_ij p^i (1-p)^(D1-i) q^j (1-q)^(D2-j)

is nonnegative on the closed square [0,1]^2 whenever every c_ij >= 0, because
every basis term is. The coefficients here are raw counts (no binomial factor
is folded in). A negative coefficient only means "uncertified"; it is not a
counterexample, since the test is sufficient but not necessary.

These two functions are reproduced from the certifier used in the original
computation (two helpers not used here and the module docstring were
replaced); the certificate fields they emit are unchanged, so certify.py
reproduces the shipped certificate files byte for byte.
"""
from fractions import Fraction as F
from itertools import product
from math import comb, prod


def evaluate_value(coefficients, degrees, point):
    """Exact value, including endpoints. No derivative / division by p or 1-p."""
    p = tuple(map(F, point))
    if len(p) != len(degrees) or any(x < 0 or x > 1 for x in p):
        raise ValueError('Point must lie in the closed probability cube')
    if any(len(k) != len(degrees) or any(a < 0 or a > d for a,d in zip(k,degrees))
           for k in coefficients):
        raise ValueError('Coefficient exponent outside declared degree lattice')
    return sum((F(c) * prod(x**k * (1-x)**(d-k)
                           for x, d, k in zip(p, degrees, opened))
                for opened, c in coefficients.items()), F(0))


def certify_difference(left, right, degrees):
    """Inputs are raw counts, not normalized Bernstein control points."""
    lattice = list(product(*(range(d+1) for d in degrees)))
    allowed = set(lattice)
    for counts in (left, right):
        if any(k not in allowed or not isinstance(v, int) or v < 0
               or v > prod(comb(d, a) for d, a in zip(degrees, k))
               for k, v in counts.items()):
            raise ValueError('Invalid event state counts')
    difference = {k: left.get(k, 0)-right.get(k, 0) for k in lattice}
    negatives = [k for k in lattice if difference[k] < 0]
    witness = min(negatives, key=lambda k: difference[k]) if negatives else None
    return dict(
        status='certified_nonnegative' if not negatives else 'uncertified',
        method='Raw independent-state counts as nonnegative Bernstein basis coefficients',
        domain='Closed cube [0,1]^g',
        degrees=list(degrees), lattice_size=len(lattice),
        positive_count=sum(x>0 for x in difference.values()),
        zero_count=sum(x==0 for x in difference.values()), negative_count=len(negatives),
        difference={','.join(map(str,k)): v for k,v in difference.items() if v},
        negative_coefficient_witness=(dict(open_counts=list(witness),
            left_count=left.get(witness,0),right_count=right.get(witness,0),
            difference=difference[witness],
            conditional_mean=str(F(difference[witness],prod(comb(d,a) for d,a in zip(degrees,witness)))),
            interpretation='Conditional on these per-group open counts, uniform edge-state average gap is negative. This is NOT a negative unconditional probability witness.')
            if witness else None),
        assumptions=['Finite known graph/event generator', 'All enumerated edge states complete',
                     'Independent Bernoulli edges', 'Equal parameter only inside each declared group',
                     'Raw coefficient counts checked against original generator separately'],
        limits='Sufficient sign test only. Grouping can conceal signed finer coefficients. No topology inference, observation identifiability, noise guarantee, or public classification follows.')
