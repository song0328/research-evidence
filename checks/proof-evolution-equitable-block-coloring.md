# P08-GEN02 independent audit: exact equitable block coloring with common leaf capacity and fresh-palette growth

## Result and precise novelty
Source Juho Lauri, arXiv:2608.14517v1, https://arxiv.org/html/2608.14517v1, Lemma6, Theorem2 and conclusion. The paper already proves no universal additive gap; its chosen family asymptotically has chi_eq/L=5/4. Dybizbański–Furmańczyk–Mkrtchyan arXiv:2002.10151v2 https://arxiv.org/pdf/2002.10151 Figure9 already has fixed ratio4/3. Our exact two-parameter family gives ratio approaching4/3 with L tending to infinity, improving the particular source asymptotic family, NOT a new best universal constant lower (constant-L tree examples reach 3/2 and known forest characterization). The universal multiplicative upper question remains unresolved; historical priority of the unbounded-L extension unconfirmed.

## Root independent audit
- Independently checked clique number, exact forced-vertex independence minimum4s, all parameter endpoint inequalities for s≥1,k≥3, shared-leaf demand lower, cyclic incidence row upper and fresh-palette growth condition. Lauri's original two anchors/single leaf case is a conceptual prior; Hall and standard equal-row binary incidence facts credited.
- Exact family: graph of central K_k with two anchors each having 2s private K_k blocks, one other central vertex with 2s−1 leaves. N=(4s+1)k−2s−1; L=k; chi_eq=floor(N/(3s+1))+1. At least one anchor color cannot exceed3s. Construct equitable exact upper with one shared leaf pool, ordinary private frequency caps4s; short-class count tracked. k=3s+1 gives q=4s+1, ratio→4/3. s=1 contains conceptual prior overlap, not counted as discovery.
- Independent feasible circulation implementation (super-source/super-sink demands reduction, unlike incremental quota maxflow) computed q0 SAT and q0−1 UNSAT on 148 cases s1..8, k3..3s+7; actual graph 45,484 total vertices,405,442 edges directly verified. Raw independent-set recursion on four small actual graphs independently confirmed alpha_min4s. Implemented fresh palette patch on independently generated exact flow witnesses, 12 two-step transports for s1..6 with 121,077 actual edges and exact old color counts unchanged; heldout direct feasibility ties. Mutation short count drop cannot preserve earlier classes; no claim target infeasible.
- Original author 504 direct case pairs and 7.83M edges, separate raw MIS and automatic period inference; these additional controls are attributed to author, not root. Exact proof of general family independent of finite extrapolation. Strong direct flow ties restricted finite cases, no runtime or AI causal advantage asserted. Root independently read prior Figure9 and Lauri line167.

## Detailed proof (independently audited above)
# P08-GEN02: shared-capacity refinement and certified fresh-palette growth for equitable block coloring
Original proof dated 2026-12-24; independently reviewed above. Distinct from cactus parity and total acquisition. Source Juho Lauri arXiv:2608.14517v1 https://arxiv.org/html/2608.14517v1, Lemma6/Theorem2/concluding open question: does a universal C satisfy χ_eq(G)≤C L(G) for connected block graphs? Author's explicit example 9/7 and asymptotic family 5/4. IMPORTANT PRIOR: Dybizbański–Furmańczyk–Mkrtchyan arXiv:2002.10151v2 https://arxiv.org/pdf/2002.10151 Figure9 already exhibits L=3,χ_eq=4, ratio4/3. Thus we do NOT claim improving universal lower from 9/7 to4/3; our new family reaches 4/3 with L→∞, distinct exact family and growth certificate. Simple forest ratio3/2 below is an elementary separate control, not firstness claim (Chang forest characterization known). Primary search for subsequent 4/3 asymptotic block-family result did not surface matching construction; not exhaustive. No public/remote/cost/participant/causal experiment.

## 1. Extracted cross-donor engine rule
P08-GEN01 donor: independently root-verified b3 recursive exact liar cactus pins https://github.com/song0328/research-evidence/blob/c9505ed77eff87945f68834b2eaed15c6bb1f6d0/checks/recursive-exact-three-lie-cactus-engine.md; five-lie proof not used as a verified donor at the original discovery time. Exact K plus reusable basis-compatible continuation, tight global resource lock equality and fail-closed missing pair gate. P08-GEN01 cylinder author note proof-evolution-engine-01-cylinder.md: upper patch automatically discovered from two direct exact proofs by common staircase cut [2,1,1], negative [2,2,1] disconnects; lower h5 tight-face refinement via exact integer weights, row LP tie and actual m11 no matching upper. These DIFFERENT math results supply two latent interface patterns: (i) resource counted by multiple local witnesses is NOT independently available (cactus shared error budget), (ii) a new upper witness is reusable only if boundary invariant under growth (cylinder cut), and refine failed projected certificate by the exact missing relationship (h5).
Here procedure automatically tests certificate pair, not model participation:
  Extract lower projection from independent local capacities. If candidate fails shared allocation, add clique-anchor Hall demand with common pool identity, not more separate individual capacities.
  Extract upper proof signature (number of equal private rows, per-color class size quota, number of short classes, forbidden anchor palette, central incidence, immutable old palette) from exact direct flow witnesses. Search smallest parameter increment preserving class-size/short-count interface. Generate disjoint fresh-color patch via cyclic row fill. Held-out exact flow verifies new result. Mutation changing short-count fails old-palette transport even though target remains colorable.
  Return exact lower+explicit upper, and certificate-preserving recurrence only in compatible range. The stronger direct flow itself solves each fixed family instance; no timing or AI performance superiority claim.
Primary AI distinction as prior: LEGO-Prover Wang et al 2310.00656 grows verified lemma library; REFACTOR Zhou et al 2402.17032 extracts reusable theorems from proofs; equal-compute study Berlot-Attwell et al 2504.03048 finds no evidence of direct/soft LEGO reuse and gains disappear at comparable compute. P08-GEN is exact artifact-level proof generation, not a causal participant test.

## 2. General reusable lower interface (Hall-type refinement of Lauri Lemma6)
For graph G, clique A of anchor vertices, pool U disjoint from A. In proper coloring each anchor has distinct color class. Outside pool upper capacity a_v=α(G−U,v), for v∈A. Equitable q coloring requires min class ℓ=floor(|V|/q), so each v must receive at least r_v=max(0,ℓ−a_v) distinct vertices from U into its class. Every u∈U eligible only for anchors nonadjacent to u. Thus for ALL subsets S⊆A,
 sum_{v∈S} r_v ≤ | union_{v∈S}(U\N(v)) |.
Proof: anchor classes disjoint, necessary eligible assignment is a bipartite matching of demanded clones to actual pool vertices, Hall. This generalizes source Lemma6's two anchors/single shared z. Necessary, NOT sufficient for arbitrary coloring; independent-set witnesses outside U and pool independence/other vertex coloring may fail. For present block-clique family all leaves eligible both anchors, so aggregate shared sum is decisive. Generic total-only insufficiency: three anchors demands1 each, pool u eligible first two, v,w only third; each individual and total demand tests pass, but subset first two has demand2, neighborhood1. No claim this artificial eligibility menu by itself is an actual member of our block family. Actual negative below.

## 3. New exact block-graph family, all s>=1,k>=3
Central clique Q=K_k with v,w,c distinct. At each of v and w attach 2s cliques K_k (sharing only anchor; all private sets pairwise disjoint). At c attach 2s−1 pendant edges (independent leaves U). Connected block graph by tree-of-cliques; number of private blocks 4s. N=k+4s(k−1)+2s−1=(4s+1)k−2s−1. ω=k.
α(G,v)=α(G,w)=4s: containing an anchor excludes central others and its own attached blocks, takes at most one private from each opposite 2s blocks plus all 2s−1 leaves and anchor. This exact independent set exists. c admits all 4s private representatives plus c (4s+1). Another central vertex can admit all private representatives and leaves. A private vertex can take one from every other attached block, plus all leaves; and a leaf can take all private representatives and other leaves. These sets at least4s, including k=3 (no ordinary central vertex needed). Thus α_min=4s. (A prior tentative stronger exact α_max=6s only for k>=4; no such claim at k3.) 
L(G)=max(k,ceil((N+1)/(4s+1)))=k because N+1=(4s+1)k−2s.
Theorem χ_eq(G)=q0=floor(N/(3s+1))+1 for ALL s>=1,k>=3.

Lower: in any proper coloring v,w distinct colors. Outside U each class at most2s+1 (anchor+opposite private reps); total available leaves2s−1. At least one anchor class contains at most s−1 leaves, size≤3s. If q<q0 then q≤floor(N/(3s+1)), hence equitable min class≥3s+1, contradiction. This is pooled-resource certificate. No monotonicity of equitable colorability assumed.

Upper: q=q0, ℓ=floor(N/q), d=(ℓ+1)q−N number of short classes (size ℓ), 1<=d<=q; if N divisible q, all short. We have q>k: N−(3s+1)k=s(k−2)−1 >=0 for s>=1,k>=3, equality only s1,k3, then floor+1 gives q>k. Also ℓ<=3s by q definition. q<=N/(3s+1)+1<=N/(2s+1) because N>=(4s+1)*3−2s−1=10s+2>=(2s+1)(3s+1)/s (difference4s−3−1/s>=0). Hence ℓ>=2s+1. (This all-k bound refines initial k>=3s+1 restriction discovered when all-long allocation failed at k3.)

Color central Q injectively 0..k−1: v=0,w=1,c=2. For all q colors choose first d short (ℓ), rest long (ℓ+1), including as many of the TWO anchor colors short as available. Every block at v uses w color once privately; every block at w uses v once. Thus anchors baseline 2s+1 each. Assign each anchor enough leaves to reach its desired class size (nonnegative). If ℓ=3s, at least one anchor short ensures total required <=(s−1)+s=2s−1. If ℓ<3s, total required<=2s−2. Put leftover leaves in one external ordinary color q−1 (not c because q>k>=3). Its desired capacity≥ℓ>=2s+1>L, so remaining required private frequency nonnegative.
For each ordinary color j=2..q−1, let f_j=desired size minus central incidence minus assigned leaves. Then 0<=f_j<=ℓ+1<=3s+1<=4s, and sum_j f_j=4s(k−2) since exactly one opposite-anchor color already placed in each private block.
Construct binary incidence matrix with 4s rows (private blocks), columns ordinary colors, column sums f_j and every row k−2: list ordinary colors in any fixed order; for a color of frequency f, assign to next f consecutive cyclic row indices, advancing global pointer by f. No repeated row within column since f<=4s. Total length multiple4s gives equal row counts k−2. Each private block now contains k−1 distinct colors excluding its anchor, central injective, leaves avoid c. No edges across private blocks except anchor, so proper. Each class has prescribed size, equitable. This is explicit all-parameter construction, not just a flow existence or finite extrapolation.

Asymptotic family k=3s+1 gives N=12s²+5s, q0=4s+1, ratio (4s+1)/(3s+1)→4/3 with L→∞, while source Lauri family asymptotic5/4. Prior fixed4/3 known, so no improvement claim for universal C merely from this. For k≥3s+1, ratio≤4/3 because q0<=((4s+1)k+s)/(3s+1)<=4k/3 when k≥3s. Small k3,s1 exact q4,N12,L3 (color witness C=[0,1,2], leaves[3], private rows [1,2],[1,2],[0,3],[0,3]); this finite ratio4/3 matches preexisting Figure9's ratio, not firstness claim.

## 4. Automatic exact-growth signature and constructive recurrence
In plateau k>=3s+1 (s fixed), N large enough that q0>=3s+2, hence d=(3s+1)q0−N in [1,3s+1] and N>=3s*q0, so ℓ=3s. Retain exact old witness, central/leaf identities, old palette disjoint from fresh. For a growth patch using ONLY fresh colors of size long3s+1, with old classes unchanged, require d invariant (number short); if ℓ unchanged this is a precise boundary condition. Source plateau d(k) repeats iff N increases by multiple of3s+1. Since N increment (4s+1)Δk, gcd(4s+1,3s+1)=1, minimal positive compatible Δk=3s+1; Δq=4s+1. New central Δk vertices use distinct fresh colors; s other fresh colors external. For new ordinary colors, required private frequency3s for each of3s+1 central fresh and3s+1 for s external; total (3s+1)*4s=4s Δk. Every f<=4s so same cyclic row fill supplies Δk new private vertices per block. Existing anchor and leaf colors unchanged, all old private colors at their original vertices; fresh colors disjoint palette. New blocks are enlarged cliques and central enlarged clique, no old-new conflict because palette disjoint, new-new within block distinct. Exact lower q increases Δq, reproduces signature. Thus recurrence gives new exact proof from any prior exact coloring in compatible plateau, not dependent on running explicit from scratch.

General row-patch lemma underlying transfer: for B equivalent rows each needs r fresh incidences, fresh column demands f_j integers, 0<=f_j<=B and sum f_j=B r necessary and sufficient for binary incidence (cyclic proof). If unequal row demands then totals alone insufficient (e.g. two rows capacities2 and0, one column demand2 cannot occur twice same row). This is a standard special Gale-Ryser matrix fact (original 2020 paper uses Ferrers and cyclic coloring); not claim new general 0/1 matrix theorem. The new interface is using it to preserve equitable coloring across growth under exact short-count gate.

Automatic discovery control: exact DIRECT flow optimize q for base k=3s+1 and succeeding k, look for first equal (ℓ,d) signature. No closed-form period supplied to this scanner. For s=1,2,3,4,7 it returns (Δk,Δq)=(4,5),(7,9),(10,13),(13,17),(22,29). Apply generated patch to first exact flow witness (not known closed-form coloring); verify old colors retained, then repeat to heldout k=3(3s+1), compare independent direct flow optimum. All match, e.g. s3 base (k,q,d)=(10,13,7), transport (20,26,7), heldout (30,39,7); direct same. General periodic arithmetic proof above supplies universal result, not data extrapolation.
Negative actual boundary: s3 k10 q13 d7 -> k11 q14 d4 (both ℓ=9). If preserving old classes unchanged and only fresh colors, cannot reduce existing number of short classes7 to4; even permitting short fresh colors won't help. Mutated Δk=1 patch fails exact boundary mass; direct flow shows target still colorable. Thus failure of specific transport, not target infeasibility.
Actual lower projection negative s3,k10,q12: N123, ℓ=10, each anchor independently could reach10 (7 nonleaf +3 leaves from pool5); they cannot simultaneously because need6 distinct leaves but only5. Direct flow q12 UNSAT, q13 SAT. This precisely refines independent capacity projection.

## 5. Direct exact baseline and independent raw-graph controls
Given q>=k, central colors normalize injectively by relabeling. Build bipartite integer flow from source to each private block (capacity k−1), and one leaf pool (capacity2s−1); each block→color cap1 except forbidden anchor; pool→color cap2s−1 except c. Color→sink lower ℓ−central incidence, upper ceil(N/q)−central incidence. First maxflow to satisfy all lower quotas (sum of lower); if impossible no full solution because restriction of any full valid assignment satisfies lower quotas. Expand color capacities to upper and augment existing flow to total N−k. Standard maxflow augmenting paths don't pass terminal sink as intermediate, so existing per-color lower quotas remain. If full feasible, integral assignment exactly proper/equitable since private blocks cliques and pool independent; this direct method exact for this restricted graph class, not solving arbitrary block graphs. No use pooled lower to select candidate q in discover (search q ascending). 
Exact actual checker: s=1..16,k=3..3s+8, 504 cases. Each explicit construction proper/equitable via actual clique edges; independent direct flow q0 SAT, q0−1 UNSAT (analytic lower covers all smaller, not assuming monotonic). 503,088 accumulated vertices,7,830,820 actual unique graph edges checked. Separate exact maximum-independent-set recurrence on actual graph adjacency using connected-component factoring and branch include/exclude, no block formula, confirms s,k=(1,3),(1,4),(2,7),(3,10),(4,13) α_min=4,4,8,12,16; e.g. N123 actual anchors α=[12,12,13], memo222. Strong direct flow ties every exact case, so interface is not required to solve finite instances, value is uniform closed form and proof transport. Real new graph structure generated from older source, not canonical source family rerun.

## 6. Prior-safe simple ratio3/2 tree check (separate, not novel claim)
Tree T_d, d>=2: a adjacent b1,b2,c; b1,b2 each d private leaves. N=2d+4, bipartition sizes2d+1 and3, so no equitable2. α_min=d+2=N/2: for b1 forced, cannot take a or its own leaves, may take b1,c and d leaves of b2 (optimal because choosing b2 would exclude d); symmetry b2. Other vertices admit size>=d+2 (all A-side vertices independent size2d+1, c can take all 2d leaves). Thus L=max(2,ceil((N+1)/(α_min+1)))=2. Explicit 3-coloring: choose Q0,Q1,Q2 balanced sizes sum N; each ceil(N/3)<=d+1 for d>=1, each >=2. a color0, b1,c color1, b2 color2. Among b1 leaves color exactly Q2−1 with2, rest0; among b2 leaves color exactly Q1−2 with1, rest0. Counts correct and edges proper. Therefore χ_eq=3. Ratio3/2 for arbitrary d≥2; e.g. d2,N8. Independent exact tree include/exclude DP per forced vertex and explicit edge coloring replay d2..100 (99 cases) passes. Chang forest characterization already implies same via α_min; not claim previously unknown theorem or model contribution. This shows universal constant in Lauri's open question must actually ≥3/2 (regardless of source's weaker explicit example); constant-L family does not alter asymptotic L→∞ result from main theorem. Primary earlier graph paper already ratio4/3 fixed, so do not mistakenly describe main theorem as stronger universal C lower than all prior.

## 7. Result signature / limits
Closed exact new two-parameter family at all s>=1,k>=3. Unbounded-L asymptotic limit4/3, contrasting source5/4, not claiming best known globally. Certified recurrence with actual immutable old color witness for plateau; exact mutated-boundary failure while direct target feasible. Independent shared-pool lower refinement reveals common-resource constraint; standard direct flow ties finite task. Generic Hall necessary certificate is not sufficient for arbitrary graphs; full universal upper C remains open. No participant/paid/remote/public actions. Reproducible self-contained checker sibling. 


## Root independent feasible-circulation verifier
```python
from collections import deque
from itertools import combinations
def graph(s,k):
    Q=list(range(k));groups=[];n=k
    for anchor in [0,1]:
        for _ in range(2*s):
            P=list(range(n,n+k-1));n+=k-1;groups.append((anchor,P))
    leaves=list(range(n,n+2*s-1));n+=2*s-1
    edges=list(combinations(Q,2))
    for a,P in groups:edges+=list(combinations([a]+P,2))
    edges +=[(2,v) for v in leaves]
    assert len(set(tuple(sorted(e)) for e in edges))==len(edges)
    return n,groups,leaves,edges
# Independent full lower-capacity feasible circulation via demands reduction (not incremental lower-quota maxflow).
def feasible(s,k,q,return_colors=False):
    n,groups,leaves,edges=graph(s,k)
    if q<k:return False
    ell,rem=divmod(n,q);hi=ell+(rem>0)
    source=0;pool=1+len(groups);cb=pool+1;sink=cb+q;SS=sink+1;TT=sink+2
    adj=[{} for _ in range(TT+1)];d=[0]*(TT+1)
    def arc(a,b,lo,up):
        assert up>=lo>=0
        adj[a][b]=up-lo
        adj[b].setdefault(a,0);d[a]-=lo;d[b]+=lo
    for i,(a,P) in enumerate(groups,1):
        arc(source,i,len(P),len(P))
        for j in range(q):
            if j!=a:arc(i,cb+j,0,1)
    arc(source,pool,len(leaves),len(leaves))
    for j in range(q):
        if j!=2:arc(pool,cb+j,0,len(leaves))
    for j in range(q):arc(cb+j,sink,max(0,ell-(j<k)),hi-(j<k))
    arc(sink,source,0,n)
    need=0
    for v in range(sink+1):
        if d[v]>0:arc(SS,v,0,d[v]);need+=d[v]
        if d[v]<0:arc(v,TT,0,-d[v])
    flow=0
    while True:
        pre={SS:None};queue=deque([SS])
        while queue and TT not in pre:
            a=queue.popleft()
            for b,c in adj[a].items():
                if c>0 and b not in pre:pre[b]=a;queue.append(b)
        if TT not in pre:break
        z=TT;g=10**9
        while pre[z] is not None:
            a=pre[z];g=min(g,adj[a][z]);z=a
        z=TT
        while pre[z] is not None:
            a=pre[z];adj[a][z]-=g;adj[z][a]+=g;z=a
        flow+=g
    if flow!=need:return False
    C=[None]*n;C[:k]=range(k)
    for i,(a,P) in enumerate(groups,1):
        used=[j for j in range(q) if adj[cb+j].get(i,0)>0]
        assert len(used)==len(P)
        for v,j in zip(P,used):C[v]=j
    used=[j for j in range(q) for _ in range(adj[cb+j].get(pool,0))]
    assert len(used)==len(leaves)
    for v,j in zip(leaves,used):C[v]=j
    assert all(C[a]!=C[b] for a,b in edges)
    c=[C.count(j) for j in range(q)];assert max(c)-min(c)<=1
    return (C,c,len(edges)) if return_colors else True
# Distinct from cyclic row fill: independently solve integer edge-flow for all candidates q around optimum.
cases=edges_checked=vertices=0
for s in range(1,9):
 for k in range(3,3*s+8):
    n=(4*s+1)*k-2*s-1;q=n//(3*s+1)+1
    assert not feasible(s,k,q-1)
    C,counts,e=feasible(s,k,q,True);cases+=1;edges_checked+=e;vertices+=n
print('flow',cases,vertices,edges_checked)
# Exact independent set size per vertex on small actual graph through bitmask recursion.
from functools import lru_cache
for s,k in [(1,3),(1,4),(2,4),(2,5)]:
 n,_,_,E=graph(s,k);N=[0]*n
 for a,b in E:N[a]|=1<<b;N[b]|=1<<a
 @lru_cache(None)
 def mis(mask):
    if not mask:return 0
    # split components to avoid exponential independent leaf blowup
    seen=0;front=mask&-mask
    while front:
        seen|=front;nb=0
        for i in range(n):
            if front>>i&1:nb|=N[i]
        front=nb&mask&~seen
    if seen!=mask:return mis(seen)+mis(mask^seen)
    a=max((i for i in range(n) if mask>>i&1),key=lambda i:(N[i]&mask).bit_count())
    p=mask^(1<<a)
    return max(mis(p),1+mis(p&~N[a]))
 vals=[1+mis(((1<<n)-1)&~(N[i]|(1<<i))) for i in range(n)]
 assert min(vals)==4*s
 print('raw MIS',s,k,n,min(vals),mis.cache_info().misses)
def palette_patch(s,k,C):
 n,G,L,E=graph(s,k);q=max(C)+1
 delta=3*s+1;k2=k+delta;n2,G2,L2,E2=graph(s,k2);q2=q+4*s+1
 T=[-1]*n2;T[:k]=C[:k];T[k:k2]=range(q,q+delta)
 for a,b in zip(L,L2):T[b]=C[a]
 for (_,P),(_,P2) in zip(G,G2):
  for a,b in zip(P,P2):T[b]=C[a]
 rowcards=[[] for i in range(4*s)];offset=0
 for j in range(q,q2):
  f=3*s+1-(j<q+delta)
  for i in range(f):rowcards[(offset+i)%(4*s)].append(j)
  offset+=f
 for (_,P),cards in zip(G2,rowcards):
  assert len(cards)==delta==len(set(cards))
  for v,j in zip(P[k-1:],cards):T[v]=j
 assert all(t>=0 for t in T) and all(T[a]!=T[b] for a,b in E2)
 counts=[T.count(j) for j in range(q2)]
 assert max(counts)-min(counts)<=1
 assert [T.count(j) for j in range(q)]==[C.count(j) for j in range(q)]
 return T,len(E2)
count=checked=0
for s in range(1,7):
 k=3*s+1;n=(4*s+1)*k-2*s-1;q=n//(3*s+1)+1
 C,_,_=feasible(s,k,q,True)
 T,e=palette_patch(s,k,C);V,f=palette_patch(s,k+3*s+1,T)
 count+=2;checked+=e+f
 assert feasible(s,3*k,max(V)+1)
print('transport',count,checked)

```

## Original author verifier
```js
function explicit(s,k){let q=Math.floor(((4*s+1)*k-2*s-1)/(3*s+1))+1,N=(4*s+1)*k-2*s-1,ell=Math.floor(N/q),d=(ell+1)*q-N;let C=Array.from({length:k},(_,i)=>i),L=[],B=Array.from({length:4*s},(_,i)=>[i<2*s?1:0]);for(let j=0;j<2;j++)for(let x=0;x<(j<d?ell:ell+1)-(2*s+1);x++)L.push(j);if(L.length>2*s-1)throw Error('leaf budget');while(L.length<2*s-1)L.push(q-1);let ptr=0;for(let j=2;j<q;j++){let f=(j<d?ell:ell+1)-Number(j<k)-L.filter(x=>x===j).length;if(f<0||f>4*s)throw Error("freq");for(let x=0;x<f;x++)B[(ptr+x)%(4*s)].push(j);ptr+=f;}return {s,k,q,N,d,C,L,B};}
function verify(W){let {s,k,q,N,d,C,L,B}=W;if(C.length!==k||L.length!==2*s-1||B.length!==4*s||new Set(C).size!==k||C[0]==null||C[1]==null||C[2]==null)throw Error("shape");let c=Array(q).fill(0);function add(x){if(x<0||x>=q||x%1)throw Error("color");c[x]++;}C.forEach(add);L.forEach(x=>{if(x===C[2])throw Error("leaf conflict");add(x)});for(let i=0;i<B.length;i++){let a=C[i<2*s?0:1],r=B[i];if(r.length!==k-1||new Set(r).size!==r.length||r.includes(a))throw Error("clique conflict");r.forEach(add);}let ell=Math.floor(N/q);if(c.reduce((a,b)=>a+b,0)!==N||c.some(x=>x!==ell&&x!==ell+1)||c.filter(x=>x===ell).length!==d)throw Error("equity "+c);return {N,q,short:d,edgeChecks:k*(k-1)/2+4*s*k*(k-1)/2+L.length,counts:c};}
function grow(W,dk,dq){let {s,k,q,N,d,C,L,B}=W;if(dq<dk)throw Error("color patch");let N2=(4*s+1)*(k+dk)-2*s-1,q2=Math.floor(N2/(3*s+1))+1,d2=(3*s+1)*q2-N2;if(q2!==q+dq||d2!==d)throw Error("boundary mass mismatch");let X={s,k:k+dk,q:q+dq,N:N2,d,C:[...C],L:[...L],B:B.map(x=>[...x])};for(let j=q;j<q+dk;j++)X.C.push(j);let ptr=0;for(let j=q;j<q+dq;j++){let f=3*s+1-Number(j<q+dk);for(let x=0;x<f;x++)X.B[(ptr+x)%(4*s)].push(j);ptr+=f;}verify(X);return X;}
function flowSolve(s,k,q){let N=(4*s+1)*k-2*s-1;if(q<k)return null;let lo=Math.floor(N/q),hi=Math.ceil(N/q),R=4*s+1,source=0,firstRow=1,firstCol=1+R,sink=firstCol+q,G=Array.from({length:sink+1},()=>[]);function edge(u,v,c){let a={v,c,orig:c,rev:G[v].length},b={v:u,c:0,orig:0,rev:G[u].length};G[u].push(a);G[v].push(b);return a;}
let rows=[],cols=[];for(let i=0;i<R;i++)edge(source,firstRow+i,i<R-1?k-1:2*s-1);for(let i=0;i<R;i++){let r=[];for(let j=0;j<q;j++)if(j!==(i<R-1?(i<2*s?0:1):2))r.push([j,edge(firstRow+i,firstCol+j,i<R-1?1:2*s-1)]);rows.push(r);}let target=0;for(let j=0;j<q;j++){let c=Number(j<k),l=lo-c,h=hi-c;if(l<0)return null;let e=edge(firstCol+j,sink,l);cols.push([e,h-l]);target+=l;}
function maxflow(){let value=0;while(true){let lev=Array(G.length).fill(-1),Q=[source];lev[source]=0;for(let i=0;i<Q.length;i++)for(let e of G[Q[i]])if(e.c>0&&lev[e.v]<0){lev[e.v]=lev[Q[i]]+1;Q.push(e.v)}if(lev[sink]<0)return value;let it=Array(G.length).fill(0);function dfs(u,f){if(u===sink)return f;for(;it[u]<G[u].length;it[u]++){let e=G[u][it[u]];if(e.c>0&&lev[e.v]===lev[u]+1){let x=dfs(e.v,Math.min(f,e.c));if(x){e.c-=x;G[e.v][e.rev].c+=x;return x;}}}return 0;}for(let z;(z=dfs(source,1e9));)value+=z;}}
let F=maxflow();if(F!==target)return null;for(let [e,delta]of cols){e.c+=delta;e.orig+=delta;}F+=maxflow();if(F!==N-k)return null;let C=Array.from({length:k},(_,i)=>i),B=[],L=[];for(let i=0;i<R;i++){let a=[];for(let [j,e]of rows[i])for(let x=0;x<e.orig-e.c;x++)a.push(j);if(i===R-1)L=a;else B.push(a);}let d=(lo+1)*q-N;return {s,k,q,N,d,C,L,B};}
function actualGraph(W){let {s,k,C,L,B}=W,A=[...C],cliques=[Array.from({length:k},(_,i)=>i)];for(let i=0;i<B.length;i++){let ids=[i<2*s?0:1];for(let c of B[i]){ids.push(A.length);A.push(c);}cliques.push(ids);}for(let c of L){cliques.push([2,A.length]);A.push(c);}let adj=Array(A.length).fill(0n),edges=0;for(let K of cliques)for(let i=0;i<K.length;i++)for(let j=i+1;j<K.length;j++){if(A[K[i]]===A[K[j]])throw Error("actual edge color");let u=K[i],v=K[j];if(!(adj[u]>>BigInt(v)&1n))edges++;adj[u]|=1n<<BigInt(v);adj[v]|=1n<<BigInt(u);}return {A,adj,edges};}
function alphaMin(W){let {A,adj}=actualGraph(W),N=A.length,all=(1n<<BigInt(N))-1n,M=new Map;function pc(x){let n=0;while(x){x&=x-1n;n++}return n}function idx(x){for(let i=0;i<N;i++)if(x>>BigInt(i)&1n)return i;return -1;}function rec(S){if(!S)return 0;let key=S.toString();if(M.has(key))return M.get(key);let i=idx(S),C=1n<<BigInt(i),P=C;while(P){let j=idx(P);P&=~(1n<<BigInt(j));let z=(adj[j]&S)&~C;C|=z;P|=z;}let z;if(C!==S)z=rec(C)+rec(S^C);else {let v=-1,deg=-1;for(let j=0;j<N;j++)if(S>>BigInt(j)&1n){let d=pc(adj[j]&S);if(d>deg){deg=d;v=j;}}let bit=1n<<BigInt(v);z=Math.max(rec(S^bit),1+rec(S&~(bit|adj[v])));}M.set(key,z);return z;}let a=Array.from({length:N},(_,i)=>1+rec(all&~((1n<<BigInt(i))|adj[i])));return {N,min:Math.min(...a),max:Math.max(...a),anchor:a.slice(0,3),memo:M.size};}

function exactFlow(s,k){for(let q=k;q<2*k+10;q++){let X=flowSolve(s,k,q);if(X){verify(X);return X;}}throw Error("flow exhausted");}
function discover(s,k){let X=exactFlow(s,k),ell=Math.floor(X.N/X.q),seen=[];for(let j=k+1;j<=k+4*s+5;j++){let Y=exactFlow(s,j),e=Math.floor(Y.N/Y.q);seen.push([j,Y.q,Y.d,e]);if(Y.d===X.d&&e===ell){let dk=j-k,dq=Y.q-X.q,P=grow(X,dk,dq),H=grow(P,dk,dq),D=exactFlow(s,H.k);if(H.q!==D.q)throw Error("heldout mismatch");let same=P.C.slice(0,X.C.length).every((a,i)=>a===X.C[i])&&P.B.every((r,i)=>r.slice(0,X.B[i].length).every((a,j)=>a===X.B[i][j]))&&P.L.every((a,i)=>a===X.L[i]);if(!same)throw Error("old colors changed");return {s,base:[k,X.q,X.d],seen,dk,dq,transport:[P.k,P.q,P.d],heldout:[H.k,H.q,H.d],directHeldout:[D.k,D.q,D.d],oldColorsPreserved:same};}}throw Error("no match");}
const tree=(d=>{let N=2*d+4,edges=[[0,1],[0,2],[0,3]],adj=Array.from({length:N},()=>[]);for(let j=0;j<d;j++){edges.push([1,4+j],[2,4+d+j]);}for(let [u,v]of edges){adj[u].push(v);adj[v].push(u);}function dp(v,p){let a=1,b=0;for(let x of adj[v])if(x!==p){let [i,e]=dp(x,v);a+=e;b+=Math.max(i,e);}return [a,b];}let alpha=adj.map((_,v)=>dp(v,-1)[0]),L=Math.max(2,Math.ceil((N+1)/(Math.min(...alpha)+1)));let Q=Array(3).fill(Math.floor(N/3));for(let i=0;i<N%3;i++)Q[i]++;let C=[0,1,2,1];for(let j=0;j<d;j++)C.push(j<Q[2]-1?2:0);for(let j=0;j<d;j++)C.push(j<Q[1]-2?1:0);if(C.length!==N||edges.some(([a,b])=>C[a]===C[b])||Q.some((x,i)=>C.filter(y=>y===i).length!==x)||L!==2)throw Error("tree");return {d,N,alphaMin:Math.min(...alpha),Q,edges:edges.length,L,ratio:3/L}});
let cases=0,edge=0,Nsum=0;for(let s=1;s<=16;s++)for(let k=3;k<=3*s+8;k++){let X=explicit(s,k);verify(X);let F=flowSolve(s,k,X.q),bad=flowSolve(s,k,X.q-1);if(!F||bad)throw Error("flow mismatch "+s+" "+k);verify(F);edge+=actualGraph(X).edges;Nsum+=X.N;cases++;}
console.log("FLOW_AND_RAW_GRAPH",JSON.stringify({cases,edge,Nsum}));
for(let [s,k] of [[1,3],[1,4],[2,7],[3,10],[4,13]])console.log("ACTUAL_ALPHA",s,k,JSON.stringify(alphaMin(explicit(s,k))));
let G=[];for(let s of [1,2,3,4,7])G.push(discover(s,3*s+1));console.log("DISCOVER_AND_HELDOUT",JSON.stringify(G));
let X=exactFlow(3,10),Y=exactFlow(3,11),failure=null;try{grow(X,1,Y.q-X.q)}catch(e){failure=String(e)}if(!failure||flowSolve(3,10,12)!==null)throw Error("negative");console.log("BREAKING_BOUNDARY",JSON.stringify({base:[X.k,X.q,X.d],target:[Y.k,Y.q,Y.d],failure,sharedPool:{q:12,min:10,eachNonleaf:7,totalNeeded:6,available:5}}));
let tc=0;for(let d=2;d<=100;d++){let z=tree(d);if(d===2||d===100)console.log("TREE_CONTROL",JSON.stringify(z));tc++;}console.log("TREE_CASES",tc);

```
