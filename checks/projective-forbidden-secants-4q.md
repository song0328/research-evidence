# Exact forbidden-intersection budget in a projective plane of order q ≥ 2

**Result.** Let Π be any finite projective plane of order q ≥ 2, including a non-Desarguesian plane. For every line L choose a forbidden set F(L) of integers, of cardinality at most q. Let T be the least possible sum of the cardinalities for which no point subset S avoids every forbidden incidence count |S ∩ L|. Then **T = 4q**.

This addresses Problem 2.3 in T. Héger and Z. L. Nagy, [Avoiding secants of given size in finite projective planes](https://arxiv.org/pdf/2409.14213v1), 2024 preprint, p. 5; [Journal of Combinatorial Designs 33 (2025), 83–93](https://doi.org/10.1002/jcd.21968). Their Construction 2.4 exhibits an impossible assignment with total q²+q+2. The proof here gives the exact smaller threshold for every q ≥ 2. The authors' single-forbidden-value theorem and Problem 2.6 about a uniform per-line cap are separate. No historical-priority or peer-review claim is made.

## Upper bound

Choose distinct lines A,B meeting at P and distinct lines C,D not through P. Permit only 0 or q+1 on A and B, q or q+1 on C, and 0 or 1 on D. Each of the four lists forbids q of the q+2 possible counts.

A and B must both be empty in S or both contained in S, since they meet at P. If empty, C misses two different points and thus cannot have q selected points. If contained, D has two different selected points and thus exceeds its permitted bound. Hence this assignment has no solution, and T ≤ 4q.

## Lower bound: matching the forbidden factors

It suffices to consider forbidden integers 0,…,q+1. Suppose there are at most 4q−1 forbidden pairs (L,f). Write an indeterminate x_p for every point and form

P(x) = ∏_(L,f) (Σ_(p in L) x_p − f).

Match each individual factor to a distinct point on its supporting line. If a matching exists, its selected variables give a squarefree monomial of full degree with strictly positive coefficient: every top-degree choice of variables contributes positively. Reducing modulo x_p²−x_p preserves that coefficient, since every originally non-squarefree monomial loses degree. A nonzero multilinear polynomial cannot vanish at every Boolean input. A nonzero evaluation is an avoiding point set.

Hall's condition for a collection of factors depends on the union of its supporting lines. For s distinct lines this union has at least s(q+1)−s(s−1)/2 points: sum sizes and subtract pair intersections. For s≤3 this is at least sq, the maximum number of selected factors. For q≥4 and s≥5 the union of any five lines has at least 5q−5 ≥ 4q−1 points. The cases q=2,3 are handled in the supplement below. Only s=4 can fail. The union is at least 4q−2; failure requires exactly 4q−1 factors on four lines with exactly 4q−2 points. The four lines must have no triple concurrence (otherwise the pair-intersection lower estimate is strict), and their lists have sizes q,q,q,q−1. All other lines have empty lists.

## The sole exceptional case for q≥3

Each of these four lines has three shared points (one with each other line) and q−2 private points. A binary choice of the six common points is a graph on four labelled vertices; selecting the intersection of lines i,j creates edge ij. If degree d is selected on a line, its possible total counts are the interval [d,d+q−2]. Private points of different lines are disjoint, so after choosing the graph they can be filled independently.

Call a degree forbidden if that entire interval is forbidden by the original list. For a list of ≤q integers the forbidden degrees have at most two values and, if two, are adjacent. This follows because intervals of length q−1 with starting points differing by at least two have union at least q+1. For the line with ≤q−1 integers there is at most one forbidden degree.

Enlarge each forbidden degree list to one of {0,1}, {1,2}, {2,3}. The corresponding allowed sets are denoted H={2,3}, E={0,3}, L={0,1}. If no H occurs the empty graph works; if no L occurs the complete graph works. When both occur, the remaining cases are as follows:
* H,L,L,E: leave E isolated, join H to both L. The complement handles H,H,L,E.
* H,L,L,L: choose a star centered at H; the complement handles H,H,H,L.
* H,H,L,L: join the two H and match each to a distinct L.
* H,L,E,E is impossible before relaxation: both E must have degree zero or both degree three. In the first case H has too few possible neighbors; in the second L has too many forced neighbors.

In the last case at least one list originally forbade at most one degree. If H is relaxed and allows 1, use a single H–L edge and isolate both E; if it instead allows 0, use the empty graph. Relaxing L follows by complement. If an E vertex is relaxed and allows 2, make the other E universal and add the edge from H to the relaxed E. Degrees are 3,2,2,1. If it allows 1, isolate the other E and join H to L and the relaxed E. Thus any relaxation gives a graph. Choose a permitted total on each line in its attainable interval and fill its private points to that total. This covers the sole Hall failure for q≥3, proving T ≥ 4q with the small-order union argument below.

## Independent finite controls

The general proof above is not an extrapolation of finite computation. The following short Python 3 program independently checks the small residual classification and an explicit order-four affine-completion model. In the latter, the four lines are y=0, x=0, y=1, x=1, with their appropriate points at infinity. It checks every binary point subset at this order. Removing the forbidden value 3 from the third line yields 128 solutions, a negative control for the exact threshold.

```python
from itertools import product, combinations
F = [(), (0,), (1,), (2,), (3,), (0,1), (1,2), (2,3)]
edges = list(combinations(range(4),2))
degrees = set()
for word in product((0,1), repeat=6):
    ds = [0]*4
    for (i,j), b in zip(edges,word):
        ds[i] += b
        ds[j] += b
    degrees.add(tuple(ds))
bad = []
special = 0
for fs in product(F, repeat=4):
    ok = any(all(x not in f for x,f in zip(d,fs)) for d in degrees)
    if any(len(f)<2 for f in fs):
        special += 1
        assert ok
    if not ok:
        bad.append(fs)
assert len(degrees)==54 and special==4015 and len(bad)==12
assert all(sorted(fs)==[(0,1),(1,2),(1,2),(2,3)] for fs in bad)
def mul(a,b):
    c=0
    while b:
        if b&1:
            c ^= a
        b >>= 1
        a <<= 1
        if a&4:
            a ^= 7
    return c
lines=[]
for m in range(4):
    for b in range(4):
        lines.append((1<<(16+m)) | sum(1<<(4*x+(mul(m,x)^b)) for x in range(4)))
for x in range(4):
    lines.append((1<<20) | sum(1<<(4*x+y) for y in range(4)))
lines.append(31<<16)
assert all(L.bit_count()==5 for L in lines)
assert all((a&b).bit_count()==1 for a,b in combinations(lines,2))
A,B,C,D=[lines[i] for i in (0,16,1,17)]
n=rel=0
for x in range(1<<21):
    a,b=(x&A).bit_count(),(x&B).bit_count()
    if a not in (0,5) or b not in (0,5):
        continue
    c,d=(x&C).bit_count(),(x&D).bit_count()
    n += c>=4 and d<=1
    rel += c>=3 and d<=1
assert (n,rel)==(0,128)
print("4096 trace systems; 4015 relaxed all feasible; 12 full obstructions")
print("PG(2,4): zero solutions; one-value relaxation 128 solutions")
```

The independent proof and scans were checked in December 2026. The cited authors' question and construction are prior work. The repeated-factor Hall argument and exact repair describe the new proof. No private datasets, source code or external data files are needed.

## Supplement: the missing orders q=2 and q=3

The construction for the upper bound works in either plane without changes. For the lower bound the only new issue in Hall's argument is the union of five lines.

For q=2, every point is omitted by exactly four of the seven lines; five distinct lines therefore cover seven points, equal to 4q−1. For q=3, five lines with no triple concurrence would give five points in the dual with no three collinear. Each chosen point would lie on four distinct secants, exhausting the four lines through it; hence there would be no tangent. Through an unchosen point, the four lines would partition the five chosen points into groups of zero or two, impossible. Thus any five lines have a triple concurrence, improving the pair-intersection union estimate by at least one, to 11=4q−1.

The sole exceptional Hall failure is therefore the same four general-position lines at both orders. At q=3, the interval length is two and the same adjacent-pair trace argument works. At q=2 the interval length is one: any degree subset of size at most two can be forbidden, including nonadjacent pairs. The following complete finite certificate verifies this last residual case; it is independent of the isomorphism type of the plane and tests all 14,641 ordered trace lists and all possible K4 degree tuples. No infeasible tuple has total forbidden degree count at most seven.

```python
from itertools import product, combinations
F = [()] + [(i,) for i in range(4)] + list(combinations(range(4),2))
E = list(combinations(range(4),2))
D = set()
for w in product((0,1), repeat=6):
    d=[0]*4
    for ((i,j),x) in zip(E,w):
        d[i]+=x
        d[j]+=x
    D.add(tuple(d))
hist = [[0,0] for _ in range(9)]
for f in product(F, repeat=4):
    t = sum(map(len,f))
    hist[t][0] += 1
    hist[t][1] += not any(all(x not in fi for x,fi in zip(d,f)) for d in D)
assert hist == [[1,0],[16,0],[120,0],[544,0],[1624,0],
                [3264,0],[4320,0],[3456,0],[1296,36]]
print("All 13345 trace systems of budget at most seven feasible.")
```

Consequently the threshold is exactly 8 and 12 at q=2 and q=3 respectively, completing the stated result for every nontrivial finite projective plane. The order-two branch uses the small finite certificate rather than the adjacent-pair argument; all other orders have the hand proof above.
