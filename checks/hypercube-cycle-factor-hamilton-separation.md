# A hypercube matching with a cycle factor but no Hamilton extension

Research proof, 2026-12-29. Source: Fink and Mütze, [Matchings in Hypercubes Extend to Long Cycles, v2, §6](https://arxiv.org/pdf/2401.01769v2#page=25); see also [Open Problems Booklet, p.46](https://tmuetze.de/papers/booklet24.pdf#page=46). The matching may have long prescribed edges of the complete bipartite graph on the cube's two parity classes; all supplementary edges must be actual hypercube edges. We give an infinite family with exactly 1+2c minimal cycles of a spanning factor and maximum length N−2c of a single cycle, where c is the number of cycles of an arbitrary prescribed permutation. Not a counterexample to the all-cube-edge Ruskey–Savage conjecture. Historical priority and peer review are not certified.

## Proof
Take k≥2, d=13+k, N=2^d, vertex (z,a). Parity of the sum of the Hamming weights of z and a determines even/odd. Lower S even w(a)≤5; lower T odd w≤6. Upper S odd w≥8; upper T even w≥7. Remaining middle D_z occurs on even z at w=6 even and 7 odd only. These sets partition vertices. All lower S cube neighbors belong to lower T, all upper S cube neighbors to upper T. Each D_z has 1716 vertices of each parity and external adjacent vertices only lower T from w6 and upper T from w7; different D_z cannot be cube-adjacent because their tails have even weight. 

Pair even tails z_i,z_i xor 3 where the first has last bit 0, i=0..m−1, m=2^(k−2). Distinct odd middle-tail r_i=z_i xor1. Put A=31,P=63,Q=127,B=255. Lower special 2-edge path (z_i,A),(r_i,A),(z_i xor3,A) uses all even-tail copies of A. Residual per-tail lower T must receive degree1 and S degree1 or2. For even tails, fractional layer flows 1→0 2,1→2 11,3→2 145,3→4 141,5→4 1287, distribute evenly on incidence edges. S degree 2,2,1428/715; delete one T layer5 A loses 1/5 at five neighbors, still in [1,2]. For odd tails flows 0→1 1,2→1 25,2→3 53,4→3 519,4→5 196,6→5 1716; S degrees 26/13,572/286,1912/1287. Special odd tail removes S=A; redistribute each incident T weight among remaining S layer5 neighbors, at least5 of original6 or8 of9; multiplier≤6/5, total<2, no decrease for remaining S. Others unchanged. All T degree1; edge flow≤1 because outgoing total1. Integral lower-upper capacity circulation proves residual degree assignment exists. Components are paths T-S or T-S-T. Upper copy via reversed/complemented 13 bits, A→B, reverses parity. Pair each lower path with reflected one, reversing reflection for 1-edge paths. Their end/start parities alternate correctly; consecutive endpoint links form a bipartite matching, including closing edge, and comprise one outer cycle. The only additional edges are physical cube edges. Every T is matched, every unmatched vertex is some S, with exact residual demand Σ_S(2−deg_M)=|T| for each side.

For each even z choose a perfect matching between layers6 and7; regular incidence graph 7-regular, Hall. Permute coordinates so P-Q included. Order matched pairs with this first. Connect odd ends to next even starts by specified bipartite edges. Last end of z_i goes to first at z_{π(i)} and similarly paired copy z_i xor3→z_{π(i)} xor3. These are distinct edges (1716 pairs per layer cycle). Every D vertex lies on specified edge; exactly 2c middle cycles for c cycles of permutation π. Full factor yields 1+2c total cycles.

No full extension can use any T-to-middle extra edge because each side's S demand exhausts all T slots. Each middle cluster internally perfectly matched and equally balanced parity, so no crossings can use a cluster except equal numbers on each side. If a cycle factor omits 2t vertices, bipartite parity forces t each side; they are unmatched S_- and S_+ only, freeing exactly2t T slots each. Every cluster touched by outside requires ≥1 slot on both sides, so ≤2t middle clusters touched; untouched clusters give ≥2c−2t cycles plus outer at least1. Thus for t≤c lower 1+2c−2t; single cycle forces at least2c omissions. For one representative per chosen π-cycle remove S centers x=(r_i,A), y=(r_i,B), the four incident path edges and the two P_jQ_j mid edges. Add A_jP_j and Q_jB_j, all four cube edges. Central specified link originally A_1-B_0 reused in reverse. The resulting path has identical outer endpoints and absorbs two whole clusters. Disjoint chosen representatives allow t repairs and produce exactly N−2t vertices in 1+2c−2t cycles. t=c yields exact longest N−2c. Any longest cycle omits 2c unmatched S vertices, whose original incident edges are distinct since all original additional S edges meet T, yielding at least4c removals; touches all2c middle clusters, requiring a missing original additional mid edge in each because original internal perfect matching on D remains saturated otherwise. At least6c old additional deletions, attained by repair. 

## Reproduction

The standalone Python program below uses an integral capacity circulation to build physical paths, obtains the middle perfect matching by independent max flow, constructs all prescribed and supplemental edges, and checks degree, distinctness, parity, cube adjacency, cycle count, and the exact repair. It reproduces sizes 32,768, 65,536, 131,072 with identity and cyclic permutations. Run on Python 3.10+ without third-party dependencies.

```python
from collections import deque
A,P,Q,B=31,63,127,255
W=1<<13
def weight(x): return x.bit_count()
def reflection(x): return int(f'{x:013b}'[::-1],2)^(W-1)
class Flow:
    def __init__(self,n): self.adj=[[] for _ in range(n)]
    def add(self,u,v,c):
        e=[v,c,len(self.adj[v])]
        self.adj[u].append(e)
        self.adj[v].append([u,0,len(self.adj[u])-1])
        return e
    def max(self,s,t):
        ans=0
        while True:
            lev=[-1]*len(self.adj); lev[s]=0; q=deque([s])
            while q:
                u=q.popleft()
                for v,c,_ in self.adj[u]:
                    if c and lev[v]<0: lev[v]=lev[u]+1;q.append(v)
            if lev[t]<0:return ans
            cur=[0]*len(self.adj)
            def dfs(u,f):
                if u==t:return f
                while cur[u]<len(self.adj[u]):
                    e=self.adj[u][cur[u]];v,c,r=e
                    if c and lev[v]==lev[u]+1:
                        d=dfs(v,min(c,f))
                        if d:
                            e[1]-=d;self.adj[v][r][1]+=d;return d
                    cur[u]+=1
                return 0
            while (d:=dfs(s,10**9)):ans+=d

def lower_paths(par,remove):
    L=[a for a in range(W) if weight(a)<=5 and (weight(a)+par)%2==0 and not(remove and a==A)]
    R=[a for a in range(W) if weight(a)<=6 and (weight(a)+par)%2==1 and not(remove and a==A)]
    li={a:i for i,a in enumerate(L)};ri={b:len(L)+i for i,b in enumerate(R)}
    s=len(L)+len(R);t=s+1;ss=t+1;tt=t+2
    f=Flow(tt+1);bal=[0]*(tt+1)
    def bound(u,v,l,h):
        bal[u]-=l;bal[v]+=l;return f.add(u,v,h-l)
    for a in L:bound(s,li[a],1,2)
    for b in R:bound(ri[b],t,1,1)
    edges=[(a,b,bound(li[a],ri[b],0,1)) for a in L for i in range(13) if (b:=a^(1<<i)) in ri]
    bound(t,s,0,10**7);demand=0
    for j in range(t+1):
        if bal[j]>0:f.add(ss,j,bal[j]);demand+=bal[j]
        elif bal[j]<0:f.add(j,tt,-bal[j])
    assert f.max(ss,tt)==demand
    nb={a:[] for a in L}
    for a,b,e in edges:
        if not e[1]:nb[a].append(b)
    assert all(1<=len(v)<=2 for v in nb.values())
    assert len(set(b for v in nb.values() for b in v))==len(R)
    return [[v[0],a,*v[1:]] for a,v in nb.items()]

def middle():
    L=[a for a in range(W) if weight(a)==6 and a!=P]
    R=[a for a in range(W) if weight(a)==7 and a!=Q]
    ri={b:len(L)+j for j,b in enumerate(R)}
    s=len(L)+len(R);t=s+1;f=Flow(t+1)
    for i in range(len(L)):f.add(s,i,1)
    for j in ri.values():f.add(j,t,1)
    es=[(a,b,f.add(i,ri[b],1)) for i,a in enumerate(L) for j in range(13) if (b:=a^(1<<j)) in ri]
    assert f.max(s,t)==len(L)
    return [(P,Q)]+[(a,b) for a,b,e in es if not e[1]]

def key(a,b): return (min(a,b),max(a,b))
def check(k,pi,even,odd,odd_full,mid):
    N=(1<<k)*W;zs=[z for z in range(1<<k) if weight(z)%2==0 and z%2==0]
    rs={z^1 for z in zs};V=lambda z,a:z*W+a
    seen=set();reps=[]
    for i in range(len(zs)):
        if i not in seen:
            reps.append(i);j=i
            while j not in seen:seen.add(j);j=pi[j]
    c=len(reps)
    low=[[V(z,A),V(z^1,A),V(z^3,A)] for z in zs]
    for z in range(1<<k):
        p=even if weight(z)%2==0 else odd if z in rs else odd_full
        low.extend([[V(z,a) for a in h] for h in p])
    paths=[]
    for l in low:
        h=[V(v//W,reflection(v%W)) for v in l]
        paths.extend([l,h if len(l)==3 else h[::-1]])
    M=set();extra=set()
    for i,p in enumerate(paths):
        extra.update(key(a,b) for a,b in zip(p,p[1:]))
        M.add(key(p[-1],paths[(i+1)%len(paths)][0]))
    for i in range(len(zs)):
        for bit in (0,3):
            z=zs[i]^bit;zn=zs[pi[i]]^bit
            for j,(a,b) in enumerate(mid):
                extra.add(key(V(z,a),V(z,b)))
                nxt=mid[(j+1)%len(mid)][0]
                M.add(key(V(z,b),V(zn if j==len(mid)-1 else z,nxt)))
    used=set()
    for a,b in M:
        assert a!=b and weight(a)%2!=weight(b)%2 and a not in used and b not in used
        used.update((a,b))
    def verify(E,omitted,want):
        assert not M&E and all(weight(a^b)==1 for a,b in E)
        adj=[[] for _ in range(N)]
        for a,b in M|E:adj[a].append(b);adj[b].append(a)
        done=set();cc=0
        for a in range(N):
            if a in omitted:assert not adj[a] and a not in used;continue
            assert len(adj[a])==2
            if a in done:continue
            cc+=1;q=[a];done.add(a)
            for v in q:
                for u in adj[v]:
                    if u not in done:done.add(u);q.append(u)
        assert cc==want and len(done)==N-len(omitted)
    verify(extra,set(),1+2*c)
    rem=set();add=set();omit=set()
    for i in reps:
        z=zs[i];r=z^1
        omit.update((V(r,A),V(r,B)))
        for j in (z,z^3):
            rem.update([key(V(j,A),V(r,A)),key(V(j,B),V(r,B)),key(V(j,P),V(j,Q))])
            add.update([key(V(j,A),V(j,P)),key(V(j,Q),V(j,B))])
    assert len(rem)==6*c and rem<=extra and not add&extra
    verify((extra-rem)|add,omit,1)
    return N,c,N-2*c

if __name__=='__main__':
    even=lower_paths(0,True);odd=lower_paths(1,True);odd_full=lower_paths(1,False);mid=middle()
    assert (len(even),len(odd),len(odd_full),len(mid))==(794,1585,1586,1716)
    for k in (2,3,4):
        m=1<<(k-2)
        for pi in (list(range(m)),[(i+1)%m for i in range(m)]):
            print('PASS',check(k,pi,even,odd,odd_full,mid))
```

Output:
```
PASS (32768, 1, 32766)
PASS (32768, 1, 32766)
PASS (65536, 2, 65532)
PASS (65536, 1, 65534)
PASS (131072, 4, 131064)
PASS (131072, 1, 131070)
```
