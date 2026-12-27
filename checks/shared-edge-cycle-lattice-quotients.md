# An explicit shared-edge realization of finite abelian cycle-lattice quotients

Date: 2026-12-27. A scoped constructive result. General homology realizability and cycle-basis determinants are classical; priority of this particular shared-edge construction has not been established.

## Statement

For a finite simple undirected graph G, orient its edges arbitrarily and write Z_1(G;Z) for its integral circulation lattice. For every finite abelian group A there is a 2-connected simple graph G and a rational basis of oriented simple cycles whose integer span L satisfies Z_1(G;Z)/L isomorphic to A. The basis cycles cover every edge of G. The construction uses prime-power chains sharing one graph edge, including actual cross-chain simple cycles. It does not claim minimum graph size, or the novelty of general homology realizability.

## Prime gadget

For p=2k+1 an odd prime, put r=k+2 and use the ordinary prism with top vertices T_i and bottom vertices B_i, cyclically indexed modulo r. Orient each side face F_i by T_i,T_(i+1),B_(i+1),B_i,T_i. Let s be the reversed top polygon. The integral circulation lattice has basis s,F_0,...,F_(r-1): subtract face multiples to eliminate all bottom edge coefficients, then vertical coefficients vanish by balance, leaving a multiple of the top polygon.

Put U_1=F_0, U_2=F_(r-1), V_j=F_j for 1<=j<=k. Select actual cycle vectors
C_1=U_1+sum(V_j), C_2=U_2+sum(V_j), D_j=s+V_j, E=s+U_1+U_2.
The two C are boundaries of strips omitting one face each, the D are single-face detours of the reversed top, and E is a detour around the two adjacent end faces. They are oriented simple cycles. The two strips cover all graph edges. With the nonclosing relations C_1=C_2=D_j=0, the quotient is free on s: V_j=-s and U_1=U_2=ks. E represents ps. Choose the reversed top edge in V_1 as the seam; both s and E use it in the same orientation.

For p=2 use K4 with vertices 0,1,2,3. Its cycle lattice coordinates relative to the star tree at 0 are the chord entries u=12, v=13, w=23. Nonclosing cycles 01230 and 01320 have coordinates u+w and v-w. Closing cycle E=02130 has coordinates -u+v, which equals 2w after the two nonclosing relations. The cycle s=0230 represents w. The edge 02 is the seam, with the same direction in s and E. The nonclosing cycles cover all six edges.

## To prime powers and arbitrary finite groups

Take a copies of the p gadget and identify their seam edges, with matching orientation and otherwise disjoint vertices. The resulting graph is simple and 2-connected: deleting any vertex leaves each gadget connected and at least one seam endpoint common. The original integer cycle lattice is the direct sum of the constituent cycle lattices: choose in each gadget a spanning tree including the seam. Their union is a spanning tree and the corresponding fundamental cycles remain entirely inside each gadget.

Keep every nonclosing cycle. Replace E_i by E_i-s_(i+1) for i<a and keep E_a. Each difference is an actual simple cross-seam cycle, because the two seam edges cancel leaving two internally disjoint endpoint-to-endpoint paths. The quotient presentation after the nonclosing relations is p s_i-s_(i+1)=0 and p s_a=0, hence is Z/p^a, rather than a split collection of p-torsion factors.

For the primary decomposition of A, glue all chains along the same edge. Choose one terminal E as an anchor and replace each other terminal by its difference with that anchor. These are again actual oriented simple cycles, and the replacement is unimodular on the relation lattice. The quotient is the direct sum of the specified primary cyclic groups. The unchanged nonclosing cycles still cover the graph. A finite quotient ensures the same number of independent rational generators as the rank. For the trivial group take a triangle and its cycle.

## Exact checks

The code below constructs literal cycle vectors and seam gluing, checks every selected support is a connected simple cycle with zero divergence, verifies coverage and graph 2-connectivity, and computes the exact Smith invariants via chord projection for representative cases. SymPy is used only for the integer Smith form; the analytic proof applies to every finite group.

```python
from collections import defaultdict
from itertools import combinations
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form

def cyc(vs):
    out=defaultdict(int)
    for u,v in zip(vs,vs[1:]+vs[:1]):
        e=tuple(sorted((u,v))); out[e]+=1 if u<v else -1
    return dict(out)
def lin(*terms):
    out=defaultdict(int)
    for c,s in terms:
        for e,z in s.items(): out[e]+=c*z
    return {e:z for e,z in out.items() if z}
def gadget(p):
    if p==2:
        E=cyc([0,2,1,3]); s=cyc([0,2,3])
        return set(combinations(range(4),2)),[cyc([0,1,2,3]),cyc([0,1,3,2])],E,s,(0,2)
    k=(p-1)//2; r=k+2
    F=[cyc([i,(i+1)%r,(i+1)%r+r,i+r]) for i in range(r)]
    s=cyc(list(reversed(range(r))))
    C1=lin(*[(1,f) for f in F[:-1]])
    C2=lin(*[(1,f) for f in F[1:]])
    D=[lin((1,s),(1,F[i])) for i in range(1,r-1)]
    E=lin((1,s),(1,F[0]),(1,F[-1]))
    return set().union(*(set(f) for f in F)),[C1,C2]+D,E,s,(2,1)
def connected(V,es):
    if not V: return True
    seen={next(iter(V))}
    while True:
        nxt=seen|{v for u,v in es if u in seen}|{u for u,v in es if v in seen}
        if nxt==seen: return seen==V
        seen=nxt
def construct(groups):
    edges=set(); rows=[]; ends=[]; nextv=2
    for p,a in groups:
        oldE=None
        for _ in range(a):
            es,C,E,s,seam=gadget(p)
            V=set().union(*map(set,es)); mp={seam[0]:0,seam[1]:1}
            for v in sorted(V-set(seam)): mp[v]=nextv; nextv+=1
            def move(c):
                return {tuple(sorted((mp[u],mp[v]))):z*(1 if mp[u]<mp[v] else -1) for (u,v),z in c.items()}
            edges|={tuple(sorted((mp[u],mp[v]))) for u,v in es}
            rows.extend(map(move,C)); E,s=move(E),move(s)
            assert E[(0,1)]==s[(0,1)]==1
            if oldE is not None: rows.append(lin((1,oldE),(-1,s)))
            oldE=E
        ends.append(oldE)
    rows.append(ends[0]); rows.extend(lin((1,e),(-1,ends[0])) for e in ends[1:])
    V=set(range(nextv))
    assert connected(V,edges) and all(connected(V-{v}, {e for e in edges if v not in e}) for v in V)
    for C in rows:
        assert set(C)<=edges and all(abs(z)==1 for z in C.values())
        W=set().union(*map(set,C))
        assert connected(W,set(C))
        assert all(sum(v in e for e in C)==2 for v in W)
        assert all(sum(z*(int(v==a)-int(v==b)) for (a,b),z in C.items())==0 for v in W)
    assert set().union(*(set(c) for c in rows))==edges
    # Any spanning tree yields an integral chord coordinate basis.
    parent={v:v for v in V}
    def root(v):
        while v!=parent[v]: v=parent[v]
        return v
    chords=[]
    for u,v in sorted(edges):
        a,b=root(u),root(v)
        if a==b: chords.append((u,v))
        else: parent[a]=b
    assert len(chords)==len(rows)
    M=Matrix([[c.get(e,0) for c in rows] for e in chords])
    return [abs(int(s)) for s in smith_normal_form(M,domain=ZZ).diagonal() if abs(s)!=1]
for G in [[(5,1)],[(3,2)],[(3,3)],[(2,2)],[(2,2),(3,2)],[(3,1),(5,1)],[(3,1),(3,1)]]:
    print(G,construct(G))
```

Expected nonunit invariant factors: 5,9,27,4,36,15,(3,3), respectively.

## Prior work and exact scope

Kavitha et al., *Cycle Bases in Graphs* (2009), https://people.mpi-inf.mpg.de/~mehlhorn/ftp/SurveyCycleBases.pdf, section 3.2, already defines the determinant of an oriented cycle basis; Lemma 3.3 constructs determinant n-2 on generalized Petersen graphs for every odd n>=5, and the literature contains many nonintegral bases. Kozlov, *Organized Collapse: An Introduction to Discrete Morse Theory*, section 3.6, https://dfklab.com/wp-content/uploads/2021/01/dmt.pdf#page=93, gives arbitrary first homology groups for finite two-dimensional simplicial complexes. Thus general realization or nontrivial torsion is not claimed as novel. The point here is an explicit shared-edge prime-power extension and a simple-cycle certificate for the full Smith quotient. Historical priority of this construction and peer review remain unconfirmed.
