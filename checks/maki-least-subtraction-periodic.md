# Least subtraction sets for a prescribed P-position set: forced-move criterion and periodic computation

This is a scoped mathematical extension, not a first refutation of Maki's conjecture. [Maki (2026), Theorems 2.1, 2.3 and 2.4, and §4 Conjecture 4.2](https://arxiv.org/html/2612.03786v1) gives the exact-cover characterization and a sufficient condition for leastness; the converse has already been refuted by [TrureTuring](https://www.trureturing.org/research/maki-2026-least-subtraction-set/) and [AFTD](https://rainwangphy.github.io/aftd-platform/blog/2026-12-04-op-2930/) on the period-five example. [Duchêne, Parreau and Rigo](https://arxiv.org/abs/1408.5274) established decidability of game invariance for suitable definable sets. Historical priority of the following particular criterion and algorithm is unconfirmed.

## Exact criterion

On the board X = N_0^d, suppose 0 belongs to W. Let M be the nonnegative vectors not in W−W. For each x outside W write C_x = {s in M : x−s is in W}. Every C_x is finite. By the exact-cover characterization, a move set realizes W precisely when it is a subset of M meeting every C_x.

If a C_x is empty, W is unrealizable. Otherwise let F be the set of s for which some C_x is exactly {s}. Every realization contains F. For s outside F, M without s still meets every C_x. Thus F is the intersection of all realizations, and a least realization exists precisely when F meets all C_x; it then equals F.

If F fails to cover C_x, take an inclusion-minimal candidate set C_y contained in C_x (it exists because C_x is finite). It has at least two elements. Partition it into two nonempty parts A,B. Neither A nor B contains another candidate set, by minimality. The move sets M without A and M without B both realize W, while their intersection fails at y. This gives a two-game negative witness.

## Pure period

Let W = p N_0 + R with 0 in R ⊆ {0,...,p−1}. The residues allowed for M are the complement of R−R modulo p. Checking all heaps in the first period decides realizability: later heaps can shift an existing move by whole periods. In a realizable game no candidate beyond the first period is a singleton, since the period shift can instead be split between target and move.

For R = {0,...,a−1} with 2 ≤ a < p, the game is realizable iff p ≥ 2a. In that case the allowed residue interval is [a,p−a]. The singleton witnesses force precisely moves a and p−a; they cover all non-P residues iff p ≤ 3a. Consequently leastness is equivalent to 2a ≤ p ≤ 3a in this family. If 2a < p < 3a, their positive difference p−2a is itself in W. This extends the prior example p=5, a=2 to an infinite family, without claiming the original counterexample.

## Eventually periodic input

Give W by explicit h prefix bits and p repeating tail bits, p≥1. Checking 0 in W is necessary. To test whether d lies in W−W, it suffices to examine w<h+p with w and w+d in W: any tail w can be reduced by periods simultaneously in both nonnegative positions. M therefore has a prefix of length h and a period-p tail.

Put B=2h+3p. Enumerate C_x below B. Above B, fix a residue c of x outside W. If two tail residues of W and M sum to c, there are at least two decompositions at every such x: their least representatives are below h+p and can transfer one whole period between them. Otherwise the candidate set has only two types: a small move s<h with W(x−s), or a growing move x−w with w<h in W and M(x−w). Both types are disjoint and their counts depend only on c. A zero count rules out realizability; a count of one contributes either a fixed forced move or a progression with step p to F. This constructs F exactly with a periodic tail starting by H=B+p.

To decide whether F covers all non-P positions, it suffices to check below C+p with C=h+H+2p: thereafter a sum's membership in W+F is periodic, since small+small is impossible, mixed sums are residue-dependent, and any matching tail residue pair fits below C. The direct nested loops take O((h+p)^2) arithmetic tests on integers of O(log(h+p)) bits and use O(h+p) bits or integer entries of storage; this is a bound in explicit input length, not a compressed encoding.

## Reproduction

The prior p=5,a=2 case is positive, p=7,a=2 gives no least (the candidates at x=4 are 3,4), and p=3,a=2 is unrealizable. The following independent first-period checker confirms the closed formulas over all 4,851 choices with p≤100. A finite checker corroborates the proved formulas rather than replacing their proof.

```python
for p in range(3,101):
    for a in range(2,p):
        R=set(range(a))
        M={s for s in range(p) if all((r+s)%p not in R for r in R)}
        candidates=[{s for s in M if x-s in R} for x in range(a,p)]
        feasible=all(candidates)
        F={next(iter(c)) for c in candidates if len(c)==1}
        least=feasible and all(c&F for c in candidates)
        assert feasible==(p>=2*a)
        assert least==(2*a<=p<=3*a)
        if feasible: assert F=={a,p-a}
print("4851 exact first-period controls PASS")
```

No Lean verification, global novelty claim, or claim about undecidable arbitrary nondefinable input.
