# Deterministic linear thinness for support-constrained perfect matchings

Research proof, 2026-12-29. This addresses the explicit question following Theorem 1.3 of Haqi and Oveis Gharan, [On Thin Perfect Matchings up to Polylogarithmic Factors (v2)](https://arxiv.org/html/2606.01330v2): the support-constrained logarithmic loss can be removed. The relaxed support-free conjecture remains open. The reciprocal connectivity charge inequality is prior sparsification mathematics (Fung–Hariharan–Harvey–Panigrahi, [Graph Sparsification by Edge-Connectivity](https://www.cs.ubc.ca/~nickhar/papers/Sparsifier/Sparsifier-Long.pdf)); the result here combines that inequality with exact minimum-weight perfect matching. Historical priority and peer review are not certified.

## Proof

Input finite undirected graph on N vertices with x a point in the perfect matching polytope (convex combination of actual perfect matching incidences, not only vertex-degree equations). Remove zero weight edges. For each positive edge uv let k(uv) be the global minimum x-capacity cut separating u,v; k≥x_uv>0. For any supported F and positive cut capacity q, every F edge crossing it has k≤q, so |F∩δS|/q ≤ Σ_{e∈F∩δS}1/k(e) ≤ Σ_{e∈F}1/k(e). For q=0 there is no supported crossing edge, hence inequality by multiplication without division.

For a connected positive component C recursively split its induced weighted graph at an actual minimum nontrivial cut of positive value λ. Every edge crossing this split has both endpoints in C and is separated in any global cut defining k(e). Restrict that global cut to C; its weight is ≥λ. Thus k(e)≥λ, and the sum of x_e/k(e) over exactly the split-crossing original edges is at most Σ x_e/λ=1. Recurse in the induced connected sides; every positive edge is charged once at the first partition separating its endpoints. There are at most N−c nontrivial splits (c original positive components), because every split raises block count at least one. Consequently Σ x_e/k(e)≤N−c.

The convex decomposition of x uses only supported matchings, by nonnegative weights. Average additive cost Σ_{e∈M}1/k(e) equals Σ x_e/k(e). Minimum weighted perfect matching M* therefore costs at most N−c. First inequality gives simultaneous (N−c)-thinness for every cut; for N≥2 at most N−1. Each component has even order and a valid restricted mixture. Solving independently tightens to max_C(|C|−1). For rational capacities, N or |E| pairs' min cuts and deterministic general-graph minimum-weight perfect matching are polynomial time; rational costs have polynomial bit lengths (common divisor products are polynomial in total encoded length). No enumeration of cuts or matching decomposition required by algorithm. For irrational real x this is still an existence proof, not bit-complexity claim.

Scope: exact order Θ(N) within support, not optimal universal constant, not necessarily optimal pointwise thin matching. Relaxed support-free O(1) conjecture and thin spanning tree separate. Source Lemma 1.2 family in fact gives m=(N−2)/2: central endpoints with cross-links to m paired vertices, no central edge. Any perfect matching must use both rare links at one index i, since if they choose distinct indices the other mates have no remaining neighbors. There are exactly m matchings M_i, x uniform. Pair cut S_i has fractional capacity 2/m and both chosen links cross, so ratio m. Conversely for any cut x equals average of all M_j, ratio≤m for every M_i. Explicit family exact m, improves the source's stated weaker m/2 lower on that family. No relaxed claim.

## Reproduction

An independent integer/rational checker below enumerates 360 finite mixtures and all 14,940 representative cuts, and checks the exact lower family for 2≤m≤9. This is a supplementary audit, not the general proof. Run with Python 3.10+; no third-party dependencies.

```python
from fractions import Fraction
from itertools import combinations
from random import Random

def pm(v):
    if not v:
        yield ()
        return
    a,*rest=v
    for b in rest:
        for suffix in pm([c for c in rest if c!=b]):
            yield ((a,b),)+suffix

def check(n, rows):
    es=list(combinations(range(n),2))
    weights={e:sum(e in m for m in rows) for e in es}
    support={e:w for e,w in weights.items() if w}
    D=len(rows)
    cuts=[]
    for s in range(1,1<<(n-1)):
        cross={e for e in es if ((s>>e[0])^(s>>e[1]))&1}
        cuts.append((cross,sum(weights[e] for e in cross)))
    kap={e:min(q for P,q in cuts if e in P) for e in support}
    B=sum(Fraction(w,kap[e]) for e,w in support.items())
    assert B<=n-1
    valid=[M for M in pm(list(range(n))) if set(M)<=support.keys()]
    objective=lambda M:sum(Fraction(D,kap[e]) for e in M)
    best=min(valid,key=objective)
    cost=objective(best)
    assert cost<=B
    for P,q in cuts:
        h=len(set(best)&P)
        assert h*D<=(n-1)*q and h*D<=cost*q
    return len(cuts)

if __name__=='__main__':
    rng=Random(72019)
    count=0
    for n in [2,4,6,8]:
        M=list(pm(list(range(n))))
        for _ in range(90):
            rows=[rng.choice(M) for j in range(rng.randint(1,20))]
            count+=check(n,rows)
    for m in range(2,10):
        rows=[tuple([(2*i+1,2*m),(2*i,2*m+1)]+[(2*j,2*j+1) for j in range(m) if j!=i]) for i in range(m)]
        for i in range(m):
            S={2*i,2*i+1}
            hits=lambda M:sum((a in S)!=(b in S) for a,b in M)
            assert hits(rows[i])==2 and sum(map(hits,rows))==2
    print('PASS fixtures=360 cuts='+str(count)+' source_family=8')
```

Output: PASS fixtures=360 cuts=14940 source_family=8
