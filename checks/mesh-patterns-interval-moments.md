# Interval composition and joint moments of mesh patterns in separable permutations

A mesh pattern is a permutation of length k together with a set of forbidden cells in its (k+1)-by-(k+1) grid. An occurrence selects k points with the specified relative order and no additional point in a shaded cell. We prove a composition rule for arbitrary pattern length and derive two exact generating-series consequences. This is a scoped mathematical contribution; historical priority and peer review are not established.

## Relation to earlier work

- Gao, Kitaev, Li and Li, [arXiv:2610.08865v1](https://arxiv.org/html/2610.08865v1), study distributions at lengths one and two, including the fourteen remaining classes in §5.
- [TrureTuring, Exact coefficients for separable mesh distributions](https://the-omega-institute.github.io/trureturing-mdbook/Blueprint/D5/S3/Combinatorics/MeshPattern/GaoDistributions.html), Theorem 1.2, already gives a checked coefficient recurrence for length-two patterns.
- Schubr, [LO-2026-0690, edition 3](https://research.luminaryoddities.org/LO-2026-0690/v/3), Lemma 4 and Theorem 2(b), records the three-counter recurrence and fixed-count algebraicity at length two; it credits Destopirow's dichotomy and prior work by Badalov. These length-two results are not new claims here.
- Classical separable-pattern popularity and the signed decomposition framework are also established, for example [Equipopularity Classes in the Separable Permutations](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v22i2p2).

The scoped extensions below are the arbitrary-length interval-indexed state, simultaneous fixed-count/residue algebraicity and the single quadratic field for all finite joint raw/factorial moment totals. No claim about full two-variable algebraicity is made.

## 1. Interval composition

Index positions and ranks of the pattern tau from 0. An interval I=[i,j) has ranks [lo,hi) if the ranks in the consecutive positions are precisely those consecutive integers. Retain only such nonempty intervals. Define C_I(p) as the count in p of the reduced pattern on I with all original shaded cells whose two indices lie in [i,j] and [lo,hi], translated by (-i,-lo), including the boundary cells. At most k(k+1)/2 counters are needed.

Let p=sigma[p_1,...,p_d] be an inflation with nonempty children. For each interval I and weak composition l_1+...+l_d=|I|, set
x_b=i+sum_{a<b} l_a and y_b=lo+sum_{sigma(a)<sigma(b)} l_a.
If l_b>0, the child's consecutive positions [x_b,x_b+l_b) must have ranks [y_b,y_b+l_b); reject the composition otherwise. Its factor is C_{[x_b,x_b+l_b)}(p_b).
If l_b=0, reject exactly when (x_b,y_b) is shaded, otherwise its factor is 1. Sum the products of factors over accepted compositions.

Proof: an occurrence assigns a sequence of consecutive selected positions and consecutive selected ranks to each child, because the child itself occupies consecutive positions and values. The l_b determine these assigned ranges uniquely. Every unselected point in a nonempty-mark child sits in a translated local cell; the inherited mask therefore tests precisely whether it is allowed. An empty-mark child lies entirely in the single prescribed cell. All conditions factor across children and every occurrence has one composition. A leaf contributes one to each singleton counter and zero to larger ones. This proves the recurrence for arbitrary inflation, not only direct and skew sums. For a binary signed tree with n leaves the bound is O(n k³) arithmetic operations, not a measured speedup or optimal complexity claim.

## 2. Exact counts and modular residues

Clip nonnegative counters at R+1. Both addition and multiplication commute with saturation (including a zero factor), so the composition recurrence induces a finite deterministic state machine. Reduction modulo a positive integer also commutes with the recurrence. The product of these finite state spaces handles any fixed finite list of patterns.

The canonical binary decomposition of nonempty separable permutations is a leaf or a direct/skew root whose left child does not have the root's sign and whose right child is arbitrary. Thus the generating functions for each finite state and root type satisfy a finite polynomial system of leaf terms z and products of positive-size child series. All unknown series vanish at z=0. The Jacobian of the equations (unknown minus right-hand side) is the identity at the origin; the formal implicit solution is algebraic. Summing the states specifying an exact occurrence count or residue proves algebraicity. This also holds for an unambiguous finite-state substitution grammar of nonempty leaves and internal arity at least two.

## 3. Joint moment totals in a single field

Assign weight |I| to the variable C_I. Each transition monomial is homogeneous for this weight, splitting it across the two children. For a monomial M of positive weight W, any transition term placing all W in one child must be M in that child and 1 in the other: all factors used their one-child term, each with coefficient 0 or 1. Every other term has positive weight strictly below W in each child.

Let T_0=(1-z-sqrt(1-6z+z²))/2 be the OGF of nonempty separable permutations. For each monomial M let L_M=z M(leaf), A_{+,M} and A_{-,M} be the signed-root totals, T_M=L_M+A_{+,M}+A_{-,M}, and B_{s,M}=L_M+A_{-s,M}. Expand the transition polynomial for sign s. Its all-left and all-right terms give
A_{s,M}=alpha_s B_{s,M}T_0+beta_s B_{s,0}T_M+the sum of mixed terms,
where alpha_s,beta_s are 0 or 1 and the mixed terms are products of lower-weight signed/unrestricted series. By induction these are already in Q(z,sqrt(1-6z+z²)). The two equations form a 2-by-2 linear system for A_{+,M},A_{-,M}. Its coefficient matrix specializes to identity at z=0, because all unweighted series of positive-size classes vanish there. It is therefore invertible over that quadratic field, proving the claim for all M. Finite polynomial combinations, in particular products of raw or factorial moments of a fixed list of mesh patterns, have totals in that same field. These totals sum over all permutations of each length; normalizing by the number of permutations is a separate operation and is not claimed to preserve algebraicity.

## Independent finite controls

Direct enumeration of every permutation through length 7, rejecting those containing 2413 or 3142, and independently checking each marked tuple for mesh pattern 123 with shaded cells (1,1),(2,2) gave:

| size | separables | count 0 / 1 / ≥2 | first raw total | second raw total |
|---:|---:|---:|---:|---:|
|1|1|1/0/0|0|0|
|2|2|2/0/0|0|0|
|3|6|5/1/0|1|1|
|4|22|12/6/4|14|22|
|5|90|28/19/43|127|311|
|6|394|65/54/275|968|3512|
|7|1806|151/150/1505|6753|34315|

A separate direct occurrence vs weak-composition comparison tested 1,200 cases using pattern lengths 1–5, two to four nonempty inflation children and masks; zero differences. These are finite checks of the recurrence, not an exhaustive classification or proof by enumeration. The proofs above are mathematical. A reproducible independent check for the explicit table is below (Python 3, no external packages):

```python
from itertools import permutations, combinations
def reduced(values):
    ordered = sorted(values)
    return tuple(ordered.index(x) for x in values)
def count(p):
    c = 0
    for ids in combinations(range(len(p)), 3):
        vals = [p[i] for i in ids]
        if reduced(vals) != (0, 1, 2):
            continue
        if any((sum(i < j for i in ids), sum(v < p[j] for v in vals))
               in {(1,1),(2,2)} for j in range(len(p)) if j not in ids):
            continue
        c += 1
    return c
for n in range(1,8):
    vals = []
    for p in permutations(range(n)):
        if any(reduced([p[j] for j in ids]) in
               {(1,3,0,2),(2,0,3,1)} for ids in combinations(range(n),4)):
            continue
        vals.append(count(p))
    print(n, len(vals), [vals.count(0), vals.count(1),
          sum(v >= 2 for v in vals)], sum(vals), sum(v*v for v in vals))
```
