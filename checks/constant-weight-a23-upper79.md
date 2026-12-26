# Upper bound on binary constant-weight codes A(23,8,6)

**Result.** A(23,8,6) ≤ 79. A(n,d,w) is the maximum number of binary words of length n, weight w and pairwise Hamming distance at least d. This improves the upper end of the 77–80 interval displayed in [Brouwer's constant-weight code table](https://aeb.win.tue.nl/codes/Andw.html) as checked December 2026. Exact value and priority are not established.

## Proof
View words as 6-subsets of a 23-point set V. Distance ≥8 iff any two intersect in at most two points, so no triple repeats. For x∈V let r_x count blocks containing x. Removing x gives edge-disjoint K5 packing in K22. Write λ_xy for blocks containing xy. Uncovered triples containing xy number c_xy=21−4λ_xy≥1 and are 1 mod4. The leave graph L_x of the packing has degrees c_xy. Let τ_x count vertices with c_xy=1 and I_x count isolated edges. Then Σ_y c_xy=462−20r_x, τ_x≥5r_x−88, τ_x≥2I_x.

### Isolated-edge lemma
An isolated leave edge yz forces y,z each to lie in exactly five blocks, whose other four vertices partition the other20 vertices W into five parts T_i and five parts S_j respectively. Each T_i∩S_j has at most one vertex, otherwise a pair repeats. Hence W is the edge set of a 4-regular simple bipartite graph on five vertices per side, isomorphic to K5,5 minus a perfect matching. Other blocks use five distinct rows and columns and are derangements of five symbols. Any two agree in at most one position. The checker below finds maximum compatible family size8. Thus the packing has ≤10+8=18 blocks.

Each vertex in K22 lies in ≤5 blocks, so r_x≤22; equality forces every leave degree1, an isolated edge and r_x≤18, contradiction. Thus r_x≤21, and r_x≥19 implies I_x=0.

### Counting uncovered triples
Let H be uncovered triples, t(h) the number of pairs in h with c_xy=1. Each saturated pair belongs to exactly one h, so Σ_h t(h)=½Σ_x τ_x. Two saturated pairs in h produce an isolated edge in L_x at their common vertex; three produce three such edges. Different triples give distinct (x,edge) pairs. Thus Σ_h max(t(h)−1,0)≤Σ_x I_x and |H|≥Σ_x(τ_x/2−I_x), each summand nonnegative.

For 80 blocks, Σ_x r_x=480=23·21−3. The deficits 21−r_x partition 3 as {3}, {2,1} or {1,1,1}. The inequality gives |H|≥187,188 or188 respectively, using nonnegative contribution at r_x=18. But 80 blocks cover exactly 80·C(6,3)=1600 triples, and |H|=C(23,3)−1600=171. Contradiction. A larger code would contain an 80-block subcode. ∎

## Reproducible checker
Run the following with Python 3; the only exhaustive ingredient is the maximum clique on 44 derangements. Every recursive child includes one candidate and removes earlier/conflicting candidates. The bound is chosen count plus remaining count. Independently replayed in JavaScript and Python; no solver or package required.

```python
from itertools import permutations
from math import comb
P=[p for p in permutations(range(5)) if all(i!=p[i] for i in range(5))]
best=nodes=0
def dfs(k,R):
    global best,nodes
    nodes+=1
    best=max(best,k)
    if k+len(R)<=best: return
    for i,p in enumerate(R):
        if k+len(R)-i<=best: break
        dfs(k+1,[q for q in R[i+1:] if sum(x==y for x,y in zip(p,q))<=1])
dfs(0,P)
assert (len(P),best,nodes)==(44,8,4429)
low=[22*17//2,(21*17+12+7)//2,(20*17+3*12)//2]
uncovered=comb(23,3)-80*comb(6,3)
assert low==[187,188,188] and uncovered==171 and min(low)>uncovered
print('44 derangements; maximum 8; 4429 nodes; bounds',low,'>',uncovered)
```

**Limits.** The counting inequality does not establish A(23,8,6)≤78; with 79 blocks one deficit-nine pattern gives 187≤191. No claim on other lengths, historical firstness or external peer review.
