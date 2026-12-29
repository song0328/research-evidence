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


## Appendix — Minimum obstructions and the order-two boundary

The numerical threshold remains 4q. For q≥5, all minimum obstructions fall into two incidence-and-list types (up to relabeling the supporting lines, not necessarily projective automorphism):

1. Four lines in general position, with forbidden lists [0,q−1], [1,q], [1,q], [2,q+1].
2. Three concurrent lines with forbidden lists [0,q−1], [1,q], [2,q+1], and a transversal with list [1,q].

To see why there are only four supporting lines, use the factor matching argument above. At most three lines have union at least sq for s lines. Five distinct lines have union at least 5(q+1)−10 = 5q−5≥4q; any more lines contain five. Thus a Hall deficit at budget 4q uses four lines, whose union has size at least 4q−2. A deficit with 4q−1 factors on those lines forces general position and capacities q,q,q,q−1. The four-line repair in the proof solves that trace; if a remaining factor lies on a fifth line, that line has at least q−3 private points, so varying one private point avoids its single forbidden count. Hence an obstruction has all 4q factors on four lines. The union size is 4q−2 or 4q−1, meaning either six distinct intersections or exactly one triple concurrency. Four concurrent lines have union 4q+1 and no deficit.

For general position, the K4 degree-pair argument in the proof gives exactly the obstructing forbidden degree lists {0,1},{1,2},{1,2},{2,3}, up to permutation. Any strict relaxation admits a graph. Blocking consecutive degrees requires the complete q-element interval of counts, giving type 1.

For three concurrent lines A,B,C and a transversal D, fix the common bit t and the three intersection bits on D. Each A,B,C has q−1 private points, so it blocks at most one shared degree r∈{0,1,2} (its q consecutive counts [r,r+q−1]). Let a,b,c count the lines blocking 0,1,2. The attainable shared degrees on D for t=0 and t=1 are respectively [a,3−b] and [b,3−c]. D has q−2 private points, so its forbidden list can block at most two consecutive shared degrees. If b=0 or 3, the union of the ranges contains both 0 and 3. If b=2, at least one of a,c vanishes, and the union spans at least two; b=1 with a=0 or c=0 also spans at least two. Only a=b=c=1 remains, and both ranges are [1,2]. Both must be forbidden on D, requiring precisely [1,q]. This is type 2, and the same interval calculation proves it obstructs. The independent 4³ choices of blocked degree (or none), 16 shared-bit assignments and three candidate adjacent pairs on D give exactly the six labelled permutations of type 2.

This structural classification does not extend unchanged to q=2. Index the seven Fano points by 1,…,7 as the nonzero binary vectors, with line n containing points p for which the parity of n AND p is zero. The seven point masks, in line order, are 42,25,76,7,82,97,52. Independent enumeration with forbidden masks of at most two of the four counts, at total budget at most 8, finds 3,222,371 labelled assignments: none obstruct below budget8, and precisely 1,120 obstruct at budget8 (448 on four lines, 420 on five, 252 on six). The six-line obstruction with forbidden count masks (0,1,2,4,8,6,6), where mask bit k denotes count k, shows the difference. Every obstruction was checked on all 128 point sets (143,360 direct checks). Here is standalone exact reproduction:

```python
from itertools import combinations
def pop(a): return a.bit_count()
L=[sum(1<<(p-1) for p in range(1,8) if pop(n&p)%2==0) for n in range(1,8)]
F=[f for f in range(16) if pop(f)<=2]
M=[[sum(1<<s for s in range(128) if not (f & (1<<pop(l&s)))) for f in F] for l in L]
counts=[0]*9; obs=[0]*9; bad=[]; row=[]
def dfs(i,b,ok):
    if i==7:
        counts[b]+=1
        if not ok:
            obs[b]+=1; bad.append(tuple(row))
        return
    for k,f in enumerate(F):
        c=pop(f)
        if b+c<=8:
            row.append(f); dfs(i+1,b+c,ok&M[i][k]); row.pop()
dfs(0,0,(1<<128)-1)
assert counts==[1,28,378,3248,19796,90384,318472,879232,1910832]
assert obs==[0]*8+[1120]
assert [sum(sum(bool(f) for f in r)==j for r in bad) for j in [4,5,6]]==[448,420,252]
assert (0,1,2,4,8,6,6) in bad
assert all(not any(all(not(f&(1<<pop(l&s))) for l,f in zip(L,r)) for s in range(128)) for r in bad)
```

The order-three and order-four equality structures are not classified here. Historical priority and external peer review are not claimed; the original numerical question and its reference remain as stated above.
