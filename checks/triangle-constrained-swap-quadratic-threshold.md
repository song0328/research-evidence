# Quadratic edge-exchange thresholds under fixed degree and triangle constraints

## Result and scope

Use labelled simple graphs. A cyclic q-edge swap deletes distinct edges (u_i,v_i) and inserts (v_i,u_{i+1}) cyclically, with a simple result in the prescribed graph space. This is the rule of Joel Nishimura, [Swap connectivity for two graph spaces between simple and pseudo graphs and disconnectivity for triangle constraints](https://arxiv.org/abs/1704.01951), §4 (2017). The paper gives finite triangle-constrained examples requiring large swaps. We prove an exact unbounded family and an asymptotically sharp extremal bound in a high-density triangle-free range.

For k≥2, m≥2k+1, n=2m, prescribe two vertices of degree m−k, 2k vertices of degree m−1, and the remaining 2m−2k−2 vertices of degree m. Require zero triangles. Let κ be the smallest K such that all realizations are connected by cyclic exchanges of at most K edges. Then

- κ=2k(m−k)−2 if m≥2k+2;
- κ=2k² if m=2k+1.

This holds both for labelled graphs and after quotienting by isomorphism. In particular m=2k+2 gives κ=n²/8−4. Thus no constant or linear-in-n bound on the allowed swap size connects every space satisfying these constraints. For all triangle-free realizations on 2m vertices with at least m²−m+2 edges, κ≤floor(m²/2)+m−2. Consequently the worst threshold in that density range is (1/8+o(1))n². This does not claim a global maximum over all densities or a mixing-time result.

## Balanced difference lemma

For two realizations of a fixed degree vector, color deleted edges red and inserted edges blue. At each vertex the two incident counts are equal. Pair red and blue half-edges locally; the alternating closed walks can be joined at a shared vertex by exchanging two pairings. When the difference is connected this gives a single alternating closed walk, hence a cyclic swap of exactly the number of deleted edges. In a triangle-free space a difference with several components can be handled one component at a time: a triangle cannot use two changing edges belonging to different components, since any two edges of a triangle share a vertex. Thus a triangle at an intermediate stage would also occur at one endpoint. This lemma is not asserted for arbitrary positive triangle-count spaces. Transposing two vertices of equal degree changes a connected balanced difference with at most 2m−2 red edges, unless there is no change. Same-type labelled realizations therefore connect at that cost.

## Classification of the realizations

Call the two centers x,y; the deficit-one set L (size 2k); and the deficit-zero set Z. The edge count is exactly m²−2k. If two Z vertices are adjacent, their neighborhoods are disjoint independent m-sets covering all vertices, forcing balanced bipartiteness. Minimum degree m−k>m/2 makes the graph connected with unique bipartition up to exchange. If m≥2k+2, then |Z|≥m, and Z cannot be independent: each such vertex needs m neighbors, forcing |Z|=m and then every opposite vertex to have degree m, contradicting the deficits.

The missing edges H of the completed balanced bipartite graph have deficit k at each center, 1 at each L vertex and 0 on Z. Total deficit on each side is 2k. There are precisely three isomorphism types:

- X: both centers on the same side, missing two disjoint k-edge stars to L.
- Y0: centers on opposite sides and adjacent in the realization, each missing the k L neighbors opposite it.
- Y1: centers on opposite sides and nonadjacent, missing xy, two (k−1)-edge stars, and one remaining L–L edge.

Existence follows by placing L entirely on the opposite side in X, or k per side in Y0/Y1; the rest are Z.

## Exact exchange distance and witnesses

Orient the partitions of X and Y so the switched set S contains p vertices from each side, p≤m/2. It contains exactly one center and k L vertices moving in opposite directions, hence p≥k and total deficit 2k. Every Y edge crossing S to its complement is absent in X. The number of such edges is the sum of degrees of S minus twice its internal edge count:

D(X,Y) ≥ 2pm−2k−2(p²−h)=2p(m−p)−2k+2h,

where h is the number of missing Y edges within S. For Y0, h=k; for Y1, h=k−1. The expression is minimized at p=k. Thus leaving X costs at least 2k(m−k)−2.

For witnesses split L=A∪C into k-element sets, put both centers on one side of X, and select k−1 Z vertices z_i on their side. Move S={x,z_1,…,z_{k−1}}∪A to the other side. Initially omit xA and yC; leave these same missing edges in Y0. The balanced difference consists of all edges between S and its complement, so one cyclic swap of length 2k(m−k) suffices. For Y1 change X's missing edges x a_k and y c_k to x c_k and y a_k, and Y0's missing edges x a_k and y c_k to xy and a_k c_k. The difference is the preceding complete cut minus precisely four edges between {x,a_k} and {y,c_k}, still connected as both cut sides have at least four vertices. A cyclic swap of length 2k(m−k)−2 results. Y0 and Y1 differ by a standard two-edge swap. Same-type transpositions fit within this bound. This proves the first threshold.

For m=2k+1, if Z is independent then |Z|=2k, each misses exactly one of the 2k+2 vertices outside Z, and exactly one edge lies outside Z. Every Z vertex must miss one endpoint of that edge by triangle-freeness. All other outside vertices have degree 2k; consequently the outside edge is xy, and Z=U∪V with k each, adjacent respectively to x,y. The entire graph is W=K_{L,Z}+xy+xU+yV. This is connected and nonbipartite. In X, the L side contains exactly one Z vertex o. Moving from W to X deletes all 2k edges oL, xy, and 2k−1 center–Z edges: total 4k, with connected balanced difference. In Y0/Y1 the L and Z sets each split k per side, hence at least 2k² W edges L–Z disappear. The Y0 partition A∪V∪{x}, C∪U∪{y}, with missing xC and yA, realizes that distance by replacing AV,CU with AC,UV. The difference is connected. Direct X→Y costs at least 2k² by the bound above. Thus the cut {X,W} to {Y0,Y1} forces 2k² and both internal connections fit, giving the second threshold.

## Dense extremal upper bound

For a triangle-free graph on r vertices with e edges, sum of squared degrees ≤re since the two neighborhoods of an edge are disjoint. Cauchy–Schwarz gives e≤floor(r²/4). If a triangle-free graph on 2m vertices has an odd cycle, choose a shortest such cycle of length ℓ≥5. It is chordless, and every outside vertex has at most two neighbors in it: three or more would give gaps ≥2 and one odd gap at most ℓ−4, yielding a shorter odd cycle. Hence total edges ≤ℓ+2(2m−ℓ)+floor((2m−ℓ)²/4)≤m²−m+1. All triangle-free realizations above that threshold are bipartite. Completing their bipartitions adds at most m−2 edges each. Two complete bipartite graphs differ by at most m² edges in symmetric difference, since changing sides on S changes precisely |S|(2m−|S|) pairs. Thus deleted-edge distance ≤floor(m²/2)+m−2; the balanced-component lemma gives the upper bound. The family above with k=floor((m−2)/2) attains the leading term, so the dense range is asymptotically sharp.

## Exact finite replay

The n=12,k=2 (m=6) case has 690 labelled realizations, all bipartite by the proof. The following independent generation uses balanced partitions with vertex 0 on one side and all allowed missing graphs satisfying the deficits. It compares all 237,705 pairs by deleted-edge distance. Thirteen edges leave components of sizes 90 and 600; fourteen connect all 690. The balanced-difference lemma justifies connectivity equivalence.

```python
from itertools import combinations
n=12; m=6; d=[2,2,1,1,1,1,0,0,0,0,0,0]
V=set(range(n)); G=[]
for A0 in combinations(range(1,n),m-1):
    A=(0,)+A0; B=tuple(sorted(V-set(A)))
    if sum(d[v] for v in A)!=4: continue
    rem=d.copy()
    def gen(i,missing):
        if i==len(A):
            if all(rem[v]==0 for v in B):
                G.append(frozenset(tuple(sorted((x,y))) for x in A for y in B)-missing)
            return
        x=A[i]
        for Y in combinations([y for y in B if rem[y]],d[x]):
            for y in Y: rem[y]-=1
            gen(i+1,missing|frozenset(tuple(sorted((x,y))) for y in Y))
            for y in Y: rem[y]+=1
    gen(0,frozenset())
assert len(G)==len(set(G))==690
def components(K):
    p=list(range(len(G)))
    def root(i):
        while p[i]!=i: i=p[i]
        return i
    for i in range(len(G)):
        for j in range(i):
            if len(G[i]-G[j])<=K:p[root(i)]=root(j)
    return sorted([sum(root(i)==r for i in range(len(G))) for r in set(map(root,range(len(G))))])
assert components(13)==[90,600]
assert components(14)==[690]
```

The proof is original to this evidence package within the stated scope; the cyclic exchange setting and finite disconnection motivation are attributed to Nishimura. A historical novelty search was bounded, and no historical-priority or external peer-review claim is made. Related claims about paths permitting temporarily positive triangle counts are not asserted here.
