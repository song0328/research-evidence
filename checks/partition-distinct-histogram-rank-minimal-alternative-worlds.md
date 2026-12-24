# Proof evolution: categorical partition count-histogram observation rank and exact joint repair 

## Scope / donors / prior
From proof-evolution-parallel-rank.md: simultaneous finite-vector-space rank-loss means determine whole low-rank histogram family, via nonzero q-Möbius rank coefficients and simultaneous projection. From distinct-coverage.md: Boolean restriction inversion and exact residual support. Transfer to relational categorical data: a random hidden categorical label map on n fixed IDs induces a partition Π; each query reveals only COUNT DISTINCT labels on a chosen subset S. We observe the distribution/histogram of that scalar over worlds, not actual labels or the full joint distribution of multiple queries. The full marginal histogram family is NOT injective, even if all subsets are allowed. New theorem quantifies exact linear information rank, supplies minimum number of extra joint collision moments, and gives sharp minimum multiset-world ambiguity for all n≥4. This is an abstract model plus real public categorical source fixture; the two world distributions are constructed alternative column-choice hypotheses, not measured random Zoo data. No speed, deployment or firstness claim.
QuickSpec / HipSpec https://arxiv.org/html/2109.03721v1 tests observational equivalence and refines conjectures; DreamProver https://arxiv.org/html/2604.26311v1 §3.1/3.2 abstracts intermediate proofs into reusable lemmas. Prior nearest mathematical technique Godsil The Möbius Function §23 and basic partition-poset inversion https://www.math.uwaterloo.ca/~cgodsil/pdfs/moebius.pdf; Krotov https://arxiv.org/abs/1512.02592 credited for prior vector-space uniform null trades (not this categorical result); Random Partition Distribution Indexed by Pairwise Information https://pmc.ncbi.nlm.nih.gov/articles/PMC5736154/ studies partition models with pairwise co-classification, not this exact operator. Strong search for exact rank of all subset count distributions found no matching formula; not proof of novelty. Standard direct matrix Gaussian elimination with identical info ties. Primary source for actual fixture: https://archive.ics.uci.edu/dataset/111/zoo and exact raw https://archive.ics.uci.edu/ml/machine-learning-databases/zoo/zoo.data. Prereg after exploratory n≤6 hosted ranks and visible discovery source, before native source heldout and rank checks: proof-evolution-partition-count-prereg.md. Native exact scripts adjacent proof-evolution-partition-zoo.py and proof-evolution-partition-ranks.py, no filesystem writes.

## Definitions and first exact result
Let X have n≥1 labeled elements. Let P range over all Bell(n) set partitions, representing all possible equality patterns of a categorical column on X. A world is a nonnegative integer multiset (or distribution) over P; let signed difference f(P). For S⊆X let b_P(S) be the number of nonempty restricted blocks of P|S (SQL count distinct, no NULLs). Observation is the whole scalar histogram H_S(j)=Σ_{P:b_P(S)=j}f(P), including S empty for total mass. Consider linear map O_r collecting all these histograms for |S|≤r, 0≤r≤n.
**Theorem 1. Over Q or R, exact rank**
R(n,r)=1+Σ_{s=2}^r binom(n,s) floor(s/2).
For r=n, R(n,n)=1+(n−1)2^(n−2), including n=1 giving 1. Thus the kernel dimension is Bell(n)−R(n,n). For normalized distributions total mass already known, affine information dimension R−1. n≤3 all distributions identifiable; n≥4 not injective. (Embedding the explicit n4 kernel proves the latter without asymptotics.) In contrast full subset means alone have rank 2^n−n including total mass, by ordinary inclusion-exclusion: b_P(S)=Σ_{∅≠T⊆S}(−1)^{|T|+1}1[T is in one block of P]; each nonempty T of size≥2 is a distinct single-nontrivial-block zeta basis coordinate. Thus full hist provides stronger rank but nowhere near enough in general.
Proof. Encode observation on S by D_S(P,z)=z^{b_P(S)}; coefficients are indicator row functions. Define triangular weighted Boolean transform
G_S(P,z)=Σ_{T⊆S}(−z)^{|S\T|}D_T(P,z).
This is invertible on families for all |S|≤r because T=S term has coefficient 1. Multiplication by monomials and addition preserve real/Q row span, inverse via subset recursion. Factoring over restricted blocks of P|S yields
G_S(P,z)=∏_{B∈P|S} g_|B|(z),
g_m(z)=z(1−z)^m +(1−z)(−z)^m
=z(1−z)[(1−z)^{m−1}+(−1)^m z^{m−1}].
Indeed block subsets T_B contribute factor z iff nonempty; use binomial theorem. g_1=0; for m≥2 g_m has degree ≤m (leading cancellation if needed), a simple zero at z=0 with coefficient +1, and g_m(1−z)=(−1)^m g_m(z). Set t=z(1−z). For s=|S|≥2, every nonzero G_S is divisible by t, degree≤s, parity under z↔1−z given by (−1)^s. Since invariant polynomials are polynomials in t (translate z−1/2, even), and anti-invariant ones (1−2z) times these, all such polynomials lie in span of t^j(1−2z)^(s mod2), j=1..floor(s/2). Conversely for each j in this range take P|S with j−1 blocks of size 2 and one block size s−2(j−1)≥2. G_S product then has exactly a zero of order j at z=0 (coefficient +1), hence these floor(s/2) polynomials independent by distinct valuations. Therefore coefficients of G_S as functions on partitions have rank exactly floor(s/2).
Independence across S: on Π(S) let zeta observable J_A(P)=1[A refines P] (all group equalities of A hold). This is a basis by triangular incidence matrix. Expand G_S=Σ_A β_{S,A}(z)J_A. If A has a singleton, every refining partition A' has that singleton; G_S(A)=0 for every such A, so triangular recursion β_{S,A}=G_S(A)−Σ_{A'<A}β_{S,A'} gives zero. Thus only A without singleton on S contribute. Extend A by singleton blocks outside S. Its nonsingleton support exactly S. Distinct S use disjoint subsets of global partition-zeta basis, so ranks add. S empty gives constant1, singleton S gives zero G. Sum yields theorem; closed form uses Σ_s s binom=n2^(n−1) and odd s count 2^(n−1). All exact, no probabilistic independence assumed.

## Theorem 2: minimum complete linear repair and constructive assembly
Suppose all scalar subset hist already available. Additional joint collision moment J_A is the probability that every block of A has constant categorical value (no need different blocks have distinct values). Query each nonsingleton block B for b(B) in SAME world/trial; conjunction b(B)=1. Can also implement by |B|−1 pair comparisons along spanning tree; total pair comparisons rank(A)=n−number of blocks. Pair-equality certificates compose transitively; separate per-block marginal probabilities do not imply conjunction.
Exactly Bell(n)−R(n,n) additional independent scalar linear observations necessary and sufficient for full arbitrary partition distribution reconstruction. Lower rank/nullspace argument; normalized world interior allows rational perturbation ±ε along kernel (or scale integer multisets). Constructive sufficient set: for each support S size≥2, omit one moment A_{S,j} with j−1 chosen pairs and one remaining block, j=1..floor(s/2), all singleton outside S. Supply every other nonsingleton-support moment J_A. Also omit bottom moment (total mass available). Number exactly deficiency. Proof: coefficient polynomial β_{S,A} defined above. For A without singleton and j blocks, G_S(A,z) has leading z^j coefficient +1; stricter refinements with nonzero β have more blocks so min order at least j+1 by induction from finest. Therefore β_{S,A}=z^j+O(z^(j+1)). Omitted β's for distinct j form independent polynomials; after subtracting known moments from G_S data, solve triangular linear system in the omitted unknowns. Then Möbius inversion gives full partition masses. No arbitrary ad hoc selection of omissions is authorized; valuation condition is gate. Can apply same argument to truncated observations, supplying all A outside known support range. This is minimal scalar linear repair, not minimum transmitted bits/nonlinear information or minimal pair-cost overall.
For any two worlds, some joint collision J_A detects difference if f≠0; the number of simultaneous subset DISTINCT queries needed for this specific J_A is #nonsingleton blocks≤floor(n/2). More generally paired equality comparison-probe H (set of edges among labels), histogram of number of true equality edges includes event all H satisfied, exactly J_{components(H)}. All histograms of ≤r comparison edges equivalent to all J_A with rank(A)≤r (one direction spanning forest; other binomial moments sum all subset conjunctions). First detecting comparison cost exactly min rank(A) with signed J_A nonzero, strong direct equality-bit test same evidence ties. This is a different cost than #distinct subset queries; don't equate. The block synchronization theorem from vector spaces cannot be applied directly to count distinct means/hist (different kernel).

## Theorem 3: globally sharp ambiguity mass and minimal joint repair for smallest example
n=4. Three perfect matchings M_1=12|34, M_2=13|24, M_3=14|23. Let D discrete, E_ab single pair ab with other singleton. Define h_i=δ_{M_i}−δ_{E_pair1}−δ_{E_pair2}+δ_D. For every proper subset S the two disjoint pairs cannot both be fully present, so scalar count hist residual of h_i is 0. Full four-set D residual polynomial z²−2z³+z⁴ common to all i. Thus h_i−h_j invisible to every scalar subset histogram. They span rank-two kernel (two independent via matching coefficients and theorem1 rank13 of15). Every integral residual is Σ a_i h_i with integer a_i (read at matching) and Σa_i=0. δ_D cancels, other support disjoint between i; L1=3Σ|a_i|≥6 for nonzero integral sum-zero a. Both positive and negative mass≥3. Achieved h_i−h_j. This is stronger than only finite enumeration.
For any n≥4, extend n4 worlds by singleton outside chosen labels; every subset b increases by deterministic number outside, preserving ambiguity. Minimum mass≥3 still: suppose equal-mass worlds of size≤2 give identical histograms for all subsets. On every ≤4 label restriction they induce restricted worlds same mass and histograms; no ambiguity at ≤3 by theorem1 and at4 by mass bound. Thus their distributions of every pair of unordered equality-edge bits agree (each pair uses at most4 labels), and individual bits agree. For a multiset of two binary vectors, all pairwise bit distributions determine full multiset: if no differing coordinate, both vectors known from marginals; otherwise pick a coordinate on which two vectors differ, label each vector by its value there, and joint marginals with it give every coordinate of both. Equality-edge bit vectors determine partitions. Contradiction unless both worlds identical. For n=1..3 none ever. Thus minimum multiset size exactly3 (also each world three distinct partitions) for all n≥4.
Explicit two worlds on four labels positive {0102,0110,0121}, negative {0101,0112,0120} in restricted growth notation. They are h_3−h_2. All scalar subset histograms agree; two simultaneous pair equality queries on (1,3) and (2,4) give number of true comparisons histogram sorted positive [0,1,1], negative [0,0,2]. When queries are distinct counts on these pairs, convert each bit to 2−b. Two queries necessary and sufficient for this exact example because every one-query distribution agrees. Repair of full n4 latent space requires two independent moments (not merely detecting this pair): any two of matching joint equality J_{M_i} suffice since Σ a_i=0. For general n, no assertion that two simultaneous scalar counts always suffice; dimension counting gives unbounded concurrency for universal identifiability: for at most r simultaneous subset counts, at most (Σ_{S⊆X}(|S|+1))^r distinct ordered elementary indicator products (padding query empty) = ((n+2)2^(n−1))^r. Bell(n) grows superexponentially; e.g. even n pairings (n−1)!! give exponential in n log n, so fixed r insufficient for all sufficiently large n. This is an existence bound, no explicit small witnesses for r>1 or sharp r classification.

## Actual public heldout / independent verification
UCI Zoo primary raw 4126 bytes, SHA256 cddc71c26ab9bc82795b8f4ff114cade41885d92720c6af29ffb69bcf73f0315, 101 rows. Categories from literal original column values; no NULLs; use source row identity (not animal name ambiguous frog), exclude ID/type in features. Composite field = exact ordered tuple, represented in SQLite by colon-delimited known numeric strings. Actual field transformations only concatenate source attributes, not edit them. Constructed world choices equally weighted three feature views.
Discovery rows zero-based (0,2,11,13) aardvark,bass,chicken,clam:
0101 breathes; 0110 tail; 0102 breathes+aquatic; 0121 breathes+hair; 0112 tail+hair; 0120 tail+aquatic.
Heldout prereg first lexicographic qualifying quadruplet rows≥50 with all six patterns realizable from one/two fields, actual FIRST tuple (50,51,52,53) mongoose,moth,newt,octopus:
0101 toothed; 0102 legs; 0110 catsize; 0121 eggs+toothed; 0112 eggs+breathes; 0120 airborne+catsize.
Python native reads original URL, verifies SHA, separate SQLite in-memory COUNT DISTINCT of actual fields all16 subsets×6 worlds×2 fixtures =192 judgments, also compares literal partition counts via Python positional sets. Both fixtures yield identical common histograms by mask 0..15:
[0,0,0];[1,1,1];[1,1,1];[2,2,2];[1,1,1];[1,2,2];[1,2,2];[2,2,3];[1,1,1];[1,2,2];[1,2,2];[2,2,3];[2,2,2];[2,2,3];[2,2,3];[2,3,3].
Actual source columns give joint pair truth values sorted positive [0,1,1], negative [0,0,2] in both fixtures. These are real source-backed alternate grouping choices, not observed time change or empirical uncertain column distribution.
Native exact integer mod101 ranks, all |S|≤r thresholds; lower bound over rationals from minor mod101, theorem provides matching upper (not numerical tolerance):
n1 Bell1 ranks[1,1]; n2 Bell2 [1,1,2]; n3 Bell5 [1,1,4,5]; n4 Bell15 [1,1,7,11,13]; n5 Bell52 [1,1,11,21,31,33]; n6 Bell203 [1,1,16,36,66,78,81]; n7 Bell877 [1,1,22,57,127,169,190,193]. Native supplied proposed extra repair moments and tested complete rank n≤5, extra counts 0,0,0,2,19 respectively. All passed. Independent exact mass enumeration n4: all multisets mass1 15 distinct hist15 no collision; mass2 120 distinct hist120 none; mass3 680 distinct hist677, 3 collision classes each2. Proof above does not depend on sweep. First failed assumption: rank-loss means/hist invertibility in parallel-rank not inherited by partition distinct hist; source witnesses explicit nonlinear joint information loss. Strong same-evidence direct matrix rank and actual SQL return same, no solver speed advantage claimed.
Practical domain: when underlying categorical equality partition changes between hidden scenarios, marginal DISTINCT stability alone fundamentally insufficient to certify joint equality. Repair is relational equality events sampled in same trial, with exact minimal scalar repair size. No real customer deployment, no unsupported firstness. Independent audit follows.

## Independent second audit
Weighted Boolean transform factors exactly; each singleton gives g1=0. For m≥2, fixed parity z↔1−z and divisibility by t=z(1−z) gives floor(s/2) polynomial rank; block choices with j blocks give distinct orders at zero. Partition-zeta triangular support argument verified, as are minimal constructive repair and normalized interior perturbation. n4 matching coefficients force integer coefficients and mass≥3; for mass≤2 pairwise equality-bit joint distribution fixes the entire unordered pair by labeling at one differing coordinate, so the extension lower bound is valid. Independent GF103 indicator matrix generated by restricted growth partitions ranks n1..6 exactly [1,2,5,13,33,81], truncated tables all match, exact rank completion extras 0,0,0,2,19,122. Separate source retrieval actual UCI zoo.data 4126 bytes SHA256 exact cddc71c26ab9bc82795b8f4ff114cade41885d92720c6af29ffb69bcf73f0315. Independent direct field tuple equivalence on actual rows 0,2,11,13 and 50,51,52,53, all six mapped partitions each and all 16 scalar subset histograms equal; same-trial joint outcomes [0,1,1] versus [0,0,2]. Author native SQLite192 separate checks. These are constructed alternate column choices, not empirical stochastic classes or real operational decisions; strong direct rank ties. Exact theorem of observable information and minimal linear repair, prior partition inversion credited. Scoped reusable alternative-world proof.

## Native fixture replay
```python
import urllib.request,hashlib,itertools as it,sqlite3,collections
b=urllib.request.urlopen("https://archive.ics.uci.edu/ml/machine-learning-databases/zoo/zoo.data",timeout=15).read()
assert hashlib.sha256(b).hexdigest()=="cddc71c26ab9bc82795b8f4ff114cade41885d92720c6af29ffb69bcf73f0315"
rows=[x.split(",") for x in b.decode().splitlines()]
names="id hair feathers eggs milk airborne aquatic predator toothed backbone breathes venomous fins legs tail domestic catsize type".split()
def canon(x):
 d={};return "".join(str(d.setdefault(a,len(d))) for a in x)
pos=["0102","0110","0121"];neg=["0101","0112","0120"];wanted=set(pos+neg)
cols=[(i,) for i in range(1,17)]+list(it.combinations(range(1,17),2))
def profile(I,C):
 return canon(tuple(rows[i][j] for j in C) for i in I)
def find(I):
 p={}
 for C in cols:
  x=profile(I,C)
  if x in wanted:p.setdefault(x,C)
  if len(p)==6:return p
con=sqlite3.connect(":memory:")
def check(I,p):
 con.execute("DROP TABLE IF EXISTS a")
 con.execute("CREATE TABLE a(i integer, "+",".join("c"+str(j)+" text" for j in range(1,17))+")")
 con.executemany("INSERT INTO a VALUES ("+",".join("?" for _ in range(17))+")",[(k,*rows[i][1:17]) for k,i in enumerate(I)])
 obs={};count=0
 for s in range(16):
  h=[]
  for world in (pos,neg):
   hh=[]
   for x in world:
    C=p[x]; key=" || ':' || ".join("c"+str(i) for i in C)
    y=con.execute("SELECT count(distinct "+key+") FROM a WHERE ((? >> i)&1)=1",(s,)).fetchone()[0]
    assert y==len(set(x[i] for i in range(4) if s>>i&1))
    hh.append(y);count+=1
   h.append(sorted(hh))
  assert h[0]==h[1]
  obs[s]=h[0]
 def joint(world):
  hh=[]
  for x in world:
   key=" || ':' || ".join("c"+str(i) for i in p[x])
   vals=[a[0] for a in con.execute("SELECT "+key+" FROM a ORDER BY i")]
   hh.append(int(vals[0]==vals[2])+int(vals[1]==vals[3]))
  return sorted(hh)
 return {"I":I,"animals":[rows[i][0] for i in I],"mapping":{x:[names[i] for i in C] for x,C in p.items()},"marginal_histograms":obs,"pair_pair_positive":joint(pos),"pair_pair_negative":joint(neg),"SQL_count":count}
I=(0,2,11,13)
p={"0101":(10,),"0110":(14,),"0102":(10,6),"0121":(10,1),"0112":(14,1),"0120":(14,6)}
assert all(profile(I,C)==x for x,C in p.items())
print("DISCOVERY",check(I,p))
for k,I in enumerate(it.combinations(range(50,101),4),1):
 p=find(I)
 if p:
  print("HOLDOUT",k,check(I,p));break
else: print("HOLDOUT NONE")
def partitions(n):
 def rec(a,m):
  if len(a)==n:yield tuple(a);return
  for i in range(m+2):yield from rec(a+[i],max(m,i))
 return list(rec([], -1))
def histcol(p):
 return tuple(int(len(set(p[i] for i in range(4) if s>>i&1))==j) for s in range(16) for j in range(5))
P=partitions(4);A=list(map(histcol,P))
for m in (1,2,3):
 d=collections.defaultdict(list)
 for ix in it.combinations_with_replacement(range(15),m):
  a=tuple(sum(A[i][j] for i in ix) for j in range(len(A[0])));d[a].append(ix)
 collisions=[v for v in d.values() if len(v)>1]
 print("mass",m,"multisets",sum(map(len,d.values())),"distinct",len(d),"collisionclasses",len(collisions),"largest",max(map(len,d.values())))

```
## Rank and repair replay
```python
import itertools as it,numpy as np
def partitions(n):
 def rec(a,m):
  if len(a)==n:yield tuple(a);return
  for i in range(m+2):yield from rec(a+[i],max(m,i))
 return list(rec([], -1))
def insert(B,a,p=101):
 a=np.array(a,dtype=np.int64)
 for i,b in B.items():
  if a[i]:a=(a-a[i]*b)%p
 k=np.flatnonzero(a)
 if len(k):
  i=int(k[0]);B[i]=a*pow(int(a[i]),-1,p)%p
for n in range(1,8):
 P=partitions(n);B={};tables=[]
 for r in range(n+1):
  for S in it.combinations(range(n),r):
   v=np.array([len(set(p[i] for i in S)) for p in P])
   for j in range(r+1):insert(B,v==j)
  want=1+sum(__import__("math").comb(n,s)*(s//2) for s in range(r+1))
  assert len(B)==want,(n,r,len(B),want)
  tables.append(len(B))
 print("RANKS",n,len(P),tables)
 if n<=5:
  omit=set()
  for r in range(2,n+1):
   for S in it.combinations(range(n),r):
    for k in range(1,r//2+1):
     blocks=[S[2*i:2*i+2] for i in range(k-1)]+[S[2*(k-1):]]
     used=set(S);blocks+= [(i,) for i in range(n) if i not in used]
     a=tuple(next(j for j,b in enumerate(blocks) if i in b) for i in range(n))
     d={};omit.add(tuple(d.setdefault(x,len(d)) for x in a))
  added=0
  for a in P:
   if a in omit or len(set(a))==n:continue
   row=[all(a[i]!=a[j] or p[i]==p[j] for i in range(n) for j in range(i)) for p in P]
   insert(B,row);added+=1
  assert len(B)==len(P)
  assert added==len(P)-tables[-1]
  print("REPAIR",n,added,len(B))

```
