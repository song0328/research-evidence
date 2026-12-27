# Exact realization of the full normalization triangle in Vizing's conjecture
Completed 2026-12-24. Public pure graph theory, 

Primary source: Mohsen Aliabadi and Elliot Krop, A 2/3 Bound for Vizing's Conjecture, arXiv:2607.01109v3, https://arxiv.org/html/2607.01109v3 , specifically §6, Proposition 6.1 and Remark 6.3. Proposition's optimized function Φ is the maximum of its Eqs. (18)–(21) and their mirrors and attains 2/3 at (p, 1/2, p, 1/2) for 0<p≤1/3. Remark 6.3 separates this free-parameter optimum from actual graph realizability and suggests additional parameter relations could restrict that optimization domain. Relevant earlier source Raphael Steiner, arXiv:2606.14414v1, https://arxiv.org/html/2606.14414v1. The elementary ingredients are standard; no priority claim. Chengyi Fang, [Extremal packing profiles for Vizing’s domination bound](https://hexagonmath.org/pdf/2612.00871v1), 9 December 2026, Theorem 1, already realizes the rational extremal segment (p,1/2) using connected split graphs and fractional domination equal to half the domination number. The narrower novelty claim here is not that segment itself: the construction realizes the full interior triangle at arbitrary prescribed fixed connectivity with fractional packing equal to domination. The product-ratio limitation still applies.

Theorem. For every rational pair 0<x<y<1, every positive integer c, and arbitrarily large multiples N of a common denominator, there exists a finite simple c-vertex-connected graph G with γ(G)=N, ρ(G)=xN, ρ^{ {2} }(G)=2yN. Moreover its fractional packing number equals γ(G). The latter implies Vizing's inequality for G against any finite graph H. Hence the closure of feasible normalized pairs is exactly 0≤x≤y≤1 even inside c-connected graphs for any fixed c.

Definitions: γ minimum cardinality of a dominating set, ρ maximum number of vertices whose closed neighborhoods are pairwise disjoint, ρ^{ {2} } maximum sum of nonnegative integer vertex weights subject to sum≤2 on each closed neighborhood. Fractional packing means nonnegative real weights with closed sums≤1. By summing neighborhood capacity over a dominating set, fractional packing≤γ and ρ^{ {2} }≤2γ. Doubling an ordinary packing gives 2ρ≤ρ^{ {2} }.

Proof. For k=2 or 3 and n divisible by k, build split graph S_k(n) from independent originals X of cardinality n and a clique Y of all k-subsets of X, each row adjacent to those k originals. Assume n≥k. Any vertex covers at most k originals, proving γ≥n/k; rows corresponding to a partition of X into k-sets dominate all vertices, so equality. Any two vertices have a common closed neighbor: originals share a row, rows share any row, and an original and row share a row containing the original. Thus ρ=1. For k=2, all originals weighted 1 form a 2-packing function of weight n; upper follows from 2γ=n. For k=3, any three integer units (allowing repetition) are jointly in the closed neighborhood of a row containing their at most three distinct original positions, since all row vertices are in that neighborhood. Therefore the 2-packing function has total at most 2; placing two units on any original attains 2. Fractional weights 1/k on all originals attain n/k and vanish on the row clique.

Take modules S_2(2a), then t disjoint copies of K_{c+1}, then S_3(3b), with a,b≥2, t≥1. Join consecutive modules with c matching edges, using c designated distinct row vertices on the split modules and c distinct anchors on each clique (one clique vertex untouched). The same anchor list is allowed on the two sides of a given intermediate clique. These edges join previously disjoint modules and have no duplicates. Choose a,b large enough that binomial(2a-1,1)≥c and binomial(3b-1,2)≥c. In each split graph deletion of fewer than c vertices leaves the row clique nonempty and each surviving original adjacent to at least one remaining row. Each K_{c+1} remains connected. Each boundary's c disjoint matching edges has at least one surviving edge, so the whole graph remains connected. This establishes c-vertex connectivity.

All invariants add exactly. For domination, each split module's original vertices can only be dominated internally and each internal vertex covers at most k originals; each clique's untouched vertex can only be dominated internally. These independent requirements force at least a+b+t selected vertices. Union of local dominating sets gives equality. For packing upper bounds, restrict any global feasible packing or 2-packing function to each module: deleting all other modules and links cannot increase closed sums; sum the known local maxima. Matching endpoints are all outside the supports of the following explicit packing witnesses: in each split module select one original for ordinary packing, use all originals weighted 1 in S_2, double one original in S_3; in each clique select its untouched vertex and double it for 2-packing. Thus every added edge joins zero-weight endpoints and changes no closed sum for the global witness. Same observation for fractional witnesses (1/2 on pair originals, 1/3 on triple originals, 1 on untouched clique vertex). Consequently (γ,ρ,ρ2)=(a+b+t,t+2,2a+2+2t), and fractional packing attains γ. Set t=xN−2, a=(y−x)N+1, b=(1−y)N+1. For large multiples of a common denominator these are integers satisfying all size and connectivity inequalities, and the claimed exact ratios follow. Interior rationals dense; universal inequalities put feasible pairs inside the closed triangle, proving closure.

Application to primary source: take any rational p in (0,1/3], x=p and y=1/2, and set H=G (or a distinct bigger realization). These actual graphs give exactly the parameter tuple from Proposition 6.1, and each listed normalized expression is at most 2/3 with Eq. (18) giving equality. For any fixed c, global infimum of Φ over actual c-connected graph pairs is exactly 2/3. Thus universal restrictions solely on realizability of these normalized ratios cannot lift that existing inequality optimization. Even unnormalized γ can be arbitrarily large, and c can grow with N under the degree bound. This does not preclude a better inequality involving product domination, finer parameters, restrictions on local aggregate variables, or a different proof.

Further distinction: these actual graph realizations satisfy full Vizing inequality against every H, so they are not sharp examples for the actual product domination ratio. Let D dominate G□H and f≥0 be the displayed fractional packing on G. For fixed g∈G, the H-projection of D restricted to N_G[g]×V(H) dominates H: (g,h) is either dominated by (g,h') with h'=h or adjacent to h, or by (g',h) with g' adjacent to g. Thus |D∩(N_G[g]×V(H))|≥γ(H). Multiply by f(g), sum; since G undirected, each D point (u,h) contributes sum_{g∈N_G[u]}f(g)≤1. Hence |D|≥γ(H)Σ f(g)=γ(H)γ(G). This familiar fractional packing product argument explains why parameter extremizers alone cannot encode an actual extremizer of Vizing. No claim of resolving the conjecture or proving a stronger universal constant.

Independent direct replay: generate actual closed-neighborhood bitsets, enumerate dominating subsets by cardinality, recursively enumerate every feasible vector with 0,1,2 entries (no optimization formula used), and check all deletion sets of cardinality <c on two small instances. Five larger actual graphs check all vertex neighborhood capacities and independent domination-target certificate. Negative control adding one edge between two positive packing vertices violates capacity. Run python verify.py.
SHA-256 verify.py 152ba2dbb5bfd5f6b4c124c79f11e409f44fd174c4d4ac1cedc592c464649c88
SHA-256 output.txt 6cd890313f77f77a6586717f1d4505d4b487f8c662d2cc402adc6fde543da643


## Checker and output
from itertools import combinations
from fractions import Fraction as Q
from math import comb

def graph(a,b,t,c):
    nb=[]; mods=[]; dom=[]; pack=[]; doubles=[]; frac={2:[],3:[],6:[]}; targets=[]
    def split(k,n):
        off=len(nb); X=list(range(off,off+n)); rows=list(combinations(X,k))
        Y=list(range(off+n,off+n+len(rows))); mask=sum(1<<v for v in Y)
        nb.extend(1<<v for v in X); nb.extend(mask|sum(1<<v for v in row) for row in rows)
        for v,row in zip(Y,rows):
            for x in row: nb[x]|=1<<v
        lookup=dict(zip(rows,Y))
        dom.extend(lookup[tuple(X[j:j+k])] for j in range(0,n,k))
        pack.append(X[0]); frac[6//k].extend(X)
        doubles.extend(((x,1) for x in X) if k==2 else [(X[0],2)])
        mods.append((X,Y[:c])); targets.append((X,k))
    def clique():
        off=len(nb); V=list(range(off,off+c+1)); m=sum(1<<v for v in V)
        nb.extend([m]*len(V)); x=V[-1]; mods.append(([x],V[:-1])); targets.append(([x],1))
        dom.append(x); pack.append(x); doubles.append((x,2)); frac[6].append(x)
    split(2,2*a)
    for _ in range(t):clique()
    split(3,3*b)
    for (_,A),(_,B) in zip(mods,mods[1:]):
        assert len(A)==len(B)==c
        for i,j in zip(A,B): nb[i]|=1<<j; nb[j]|=1<<i
    weights=[(pack,1),([v for v,w in doubles if w==1],1),([v for v,w in doubles if w==2],2)]
    def mask(vs):return sum(1<<v for v in vs)
    def valid(groups,cap):
        groups=[(mask(vs),w) for vs,w in groups]
        return max(sum((N&m).bit_count()*w for m,w in groups) for N in nb)<=cap
    assert (lambda m:m==(1<<len(nb))-1)(__import__('functools').reduce(int.__or__,(nb[v] for v in dom)))
    assert valid([(pack,1)],1)
    assert valid(weights[1:],2)
    assert valid([(vs,w) for w,vs in frac.items()],6)
    assert sum(w*len(vs) for w,vs in frac.items())==6*(a+b+t)
    for vs,k in targets:
        m=mask(vs)
        assert max((N&m).bit_count() for N in nb)==k
    assert all(sum(bool(N&mask(vs)) for vs,k in targets)<=1 for N in nb)
    return nb,(len(dom),len(pack),sum(w for v,w in doubles)),mods

def brute(nb):
    n=len(nb); allmask=(1<<n)-1
    from functools import reduce
    for k in range(n+1):
        if any(reduce(int.__or__,(nb[v] for v in S),0)==allmask for S in combinations(range(n),k)):break
    def packing(cap):
        best=0; states=0
        def dfs(i,u1,u2,total):
            nonlocal best,states
            states+=1
            if i==n:
                best=max(best,total);return
            dfs(i+1,u1,u2,total)
            m=nb[i]
            if cap==1:
                if not m&u1: dfs(i+1,u1|m,0,total+1)
            else:
                if not m&u2:dfs(i+1,u1|m,u2|(u1&m),total+1)
                if not m&u1:dfs(i+1,u1|m,u2|m,total+2)
        dfs(0,0,0,0)
        return best,states
    p,s=packing(1); p2,s2=packing(2)
    return (k,p,p2),(s,s2)

def connected_after(nb,deleted):
    alive=((1<<len(nb))-1)^sum(1<<v for v in deleted)
    seen=alive&-alive
    while True:
        r=seen; tmp=seen
        while tmp:
            bit=tmp&-tmp; tmp^=bit; r|=nb[bit.bit_length()-1]&alive
        if r==seen:return seen==alive
        seen=r

for c in (1,3):
    nb,expect,mods=graph(2,2,1,c)
    actual,states=brute(nb)
    assert actual==expect==(5,3,8)
    count=0
    for k in range(c):
        for cut in combinations(range(len(nb)),k):
            assert connected_after(nb,cut); count+=1
    print('brute',c,len(nb),actual,'packing_states',states,'cuts',count)
for x,y,N,c in [(Q(1,3),Q(1,2),12,3),(Q(1,4),Q(1,2),16,5),(Q(1,5),Q(1,2),20,7),(Q(1,5),Q(3,5),20,3),(Q(1,4),Q(3,4),16,9)]:
    a=int((y-x)*N+1); b=int((1-y)*N+1); t=int(x*N-2)
    nb,(g,r,r2),mods=graph(a,b,t,c)
    assert (Q(r,g),Q(r2,2*g))==(x,y)
    if y==Q(1,2) and x<=Q(1,3):
        phi=max(Q(2,3),(3+x-2*y+x*y)/4,x+y*(1-x),(2-x)/3,Q(3,4)-y/2,x,Q(1,2))
        assert phi==Q(2,3)
    print('ratio',x,y,'c',c,'vertices',len(nb),'invariants',g,r,r2)
# Negative control: make two previously separate packing-positive vertices adjacent.
nb,_,mods=graph(2,2,1,1); x=mods[0][0][0]; y=mods[1][0][0]
nb[x]|=1<<y;nb[y]|=1<<x
assert (nb[x]&((1<<x)|(1<<y))).bit_count()==2
print('negative control rejects positive endpoints; ALL_PASS')

```

Output:
```
brute 1 38 (5, 3, 8) packing_states (8077, 788909) cuts 1
brute 3 40 (5, 3, 8) packing_states (7632, 856231) cuts 821
ratio 1/3 1/2 c 3 vertices 1380 invariants 12 4 12
ratio 1/4 1/2 c 5 vertices 3019 invariants 16 4 16
ratio 1/5 1/2 c 7 vertices 5610 invariants 20 4 20
ratio 1/5 3/5 c 3 vertices 3131 invariants 20 4 24
ratio 1/4 3/4 c 9 vertices 661 invariants 16 4 24
negative control rejects positive endpoints; ALL_PASS

```

## Prior-work and claim scope
Aliabadi–Krop §6 free bound 2/3. Fang, 9 Dec 2026 https://hexagonmath.org/pdf/2612.00871v1 Theorem1 already realizes the rational extremal segment using connected split graphs and smaller fractional domination. Distinct scope here full rational triangle interior and arbitrary prescribed vertex connectivity with fractional packing equal domination; not first extremal-line realization.

Fang already realizes the extremal line; no actual 2/3 product extremizer or Vizing conjecture proof.
