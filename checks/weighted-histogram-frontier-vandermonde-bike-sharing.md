# Proof evolution: weighted-sum hyperplane observation frontier 

## Motivation, scope and strongest prior
Donor 1, proof-evolution-partition-count.md (root audited): anchored subset inversion separates supports, exact rank and joint repair; Donor 2, proof-evolution-parallel-rank.md: tensor subspace kernels and constructive separating context. New operator below combines anchored expansion with moving one-dimensional tensor annihilators. Different actual public source: UCI Bike Sharing hourly casual demand sequence, not Zoo or vector-space experiments. Two worlds are constructed disjoint sets of actual observed consecutive-hour windows (not population distribution, not actual counterfactual changes). Mathematical observations exact finite histograms of sums, not predictions, privacy guarantee, or finite-precision sensing.
Closest prior: Hajdu & Tijdeman, Algebraic aspects of discrete tomography, J. reine angew. Math. 534 (2001),119–128, Theorem1 etc https://math.unideb.hu/sites/default/files/inline-files/disctom8.pdf and author book https://pub.math.leidenuniv.nl/~tijdemanr/DiscTom.pdf §3. Classical line-sum switching polynomials; in dimension two our weighted sum level sets are lines so the two-dimensional special case is known by this prior. They also treat higher-dimensional *line* sums, distinct from our sums on full hyperplanes with one normal vector in n≥3. Pagani & Pianta, Power sum polynomials in a discrete tomography perspective, https://arxiv.org/abs/2104.11621, finite geometry ghosts and two-dimensional connection. Godsil §23 / Krotov subspace trades credited previous donor, not novel generic support proofs. Search of exact higher-dimensional bounded coefficient frontier, tensor annihilator, hyperplane weighted histogram found no matching formula, not global firstness. Strong direct observation matrix rank / direct SQL with same evidence ties; no superiority or speed/causal claim. QuickSpec & DreamProver-inspired workflow: initial low ranks suggest exact frontier, abstract proof, predecl actual dataset heldout, explicit positivity failure. Prereg adjacent proof-evolution-weighted-sums-prereg.md.

## Model
Integer alphabet {0,...,q−1}, q≥2, n coordinates, world nonnegative integer multiset of x∈alphabet^n; signed difference f and generating polynomial F(X)=Σ_x f(x)X_1^{x_1}...X_n^{x_n}, degree≤q−1 per variable. A weight vector w supplies full exact histogram of Σ w_i x_i; signed histogram zero iff F(t^{w_1},...,t^{w_n})=0 for all t>1. Even real weights are allowed mathematically: finite functions t^a with distinct real a independent by highest exponent; no approximation. A weight menu C includes 0 and finitely many distinct positive real numbers. All w∈C^n are allowed. Total mass obtained at zero vector. If weights integer, generating polynomial substitution literal. Observation linear map over Q/R.
Anchored split: unique F(X)=Σ_{S⊆[n]} F_S(X_S) where F_S depends only on variables S and divisible by Π_{i∈S}(X_i−1), including constant for empty. E.g. expand in powers X_i−1 and group support. If F vanishes on all allowed w, each F_S(t^{w_i},i∈S)=0 for every choice positive weights on S, by setting outside S zero and inducting over subsets. Converse obvious summation. Write F_S=Π(X_i−1)Q_S with deg_i Q_S≤q−2. Each nonempty support kernel independent, because positive t and weights make pre-factor nonzero.

## Theorem A: exact unweighted subset-histogram rank and minimum linear repair
For weights 0 or1 and subsets |S|≤r, rank
R(q,n,r)=Σ_{s=0}^r binom(n,s)[1+s(q−2)].
Full rank = 2^n+(q−2)n2^(n−1). For coordinate-dependent levels q_i≥2, replace s(q−2) by Σ_{i∈S}(q_i−2). Proof: the raw family observation for S is F restricted to X_i=t inside, 1 outside; Boolean inversion extracts F_S(t,...,t). Put u=t−1. All anchored coefficients from support S are indexed by a_i∈{1,...,q_i−1}; each contributes u^(Σ a_i). Every total from |S| through Σ(q_i−1) attainable (sum of intervals). Thus per support rank =1+Σ(q_i−2), rows different supports independent after inversion. For empty rank1. Exact minimal additional scalar linear moments for full recovery = product q_i−R(q_i,n,n); normalized distributions same total fixed. Constructive: Taylor coefficient of multi-index a equals mixed binomial moment M_a=Σ_x f(x)Π binom(x_i,a_i), by binomial expansion. Existing observations supply one sum over each group (same support S and total degree). Keep all M_a in each group except one, recover omitted by subtraction; invert Taylor shift. This is sharp scalar linear repair, not number of transmitted bits or arbitrary nonlinear compression.
For unweighted q≥3,n≥2, ambiguity multiset minimum mass3: q3 n2 explicit determinant below; embedding with fixed remaining values works. No mass1 ambiguity because coordinate hists determine singleton. For mass2, each coordinate hist gives its two possible values. If all coordinates equal within a world, known. Otherwise choose differing coordinate i to label records by values a≠b. For any other coordinate j values c≠d, the two possible couplings produce pair-sum multisets {a+c,b+d} vs{a+d,b+c}; equal only if a=b or c=d (compare matching or swapped). Thus all pair-sum hists recover association to i, then both full vectors. For q2 all n injective by rank formula. This is separate from first dimension theorem below.

## Theorem B: sharp higher-dimensional bounded-menu frontier and unique ghost
Let C={0,c_1,...,c_W}, W≥1, distinct strictly positive real c_i, q=W+2. Set m=W+1=q−1. 
1. For n≤W, all weighted-sum histogram observations identify the full world, rank q^n.
2. At n=m exact kernel dimension ONE over Q/R, spanned by
F_*(X)=Π_{i=1}^m (X_i−1) Π_{1≤i<j≤m}(X_j−X_i)
(up to global sign). Thus first ambiguous dimension m, rank q^m−1. For n>m, embedding this kernel into first m coordinates times fixed monomial for others gives ambiguity; no claim full higher-dimensional kernel.
3. Primitive F_* has exactly q! nonzero monomials with ±1 coefficients, all distinct, each sign q!/2. Consequently any two different equal-hist integer worlds at first dimension have ≥q!/2 mass in each after cancellation, achieved by the positive/negative supports (indeed simple sets). No integrality assumptions for rank claim; for integer kernel scalar must be integer because one coefficient ±1.
4. For any new w, F_*(t^w)≠0 iff all w_i nonzero and pairwise distinct (real w, even outside positive menu). Hence one new observation with m distinct nonzero weights suffices and is necessary at first dimension. In fact ONE scalar histogram bin enough: regard weights [w_1,...,w_m,0]; rearrangement inequality gives unique smallest score over permutations of exponents 0..m (opp orders), coefficient ±1, so count in that bin determines ghost coefficient. In contiguous menu 0..W, minimal maximum nonnegative integer weight W+1. Choose w=(1,...,m), minimum score Σ_{i=0}^m i(m−i)=m(m+1)(m−1)/6. 
Proof:
For each nonempty support S of size s, anchored Q_S has per-coordinate degree≤W, lying in tensor V^⊗s with V=polynomials deg≤W over R, dim m. For fixed t>1, quotient by evaluations at t^{c_j}, j=1..W, has kernel L_t=span(g_t), g_t(X)=Π_{j=1}^W(X−t^{c_j}); W distinct nodes, surjective evaluation (interpolation). Evaluation of Q_S at all positive weight tuples is tensor evaluation map, kernel K_t=Σ_{i=1}^s V^{⊗(i−1)}⊗L_t⊗V^{⊗(s−i)} (extend line to basis or quotient). Thus true kernel = ∩_{t>1} K_t.
The g_t span V: coefficients of X^{W−j} are signed elementary symmetric sums of t^{c_i}, whose largest exponents are sum of j largest c_i, strictly increasing in j as c_i>0. Each has nonzero highest coefficient; any nontrivial linear functional on g_t chooses largest of these exponents, so cannot vanish identically (t→∞). Hence select m values t_1,...,t_m >1 with g_{t_i}=e_i independent. In this basis K_{t_i} is span of tensor words containing e_i at least once. Intersection of these m coordinate subspaces is span of words containing ALL m basis letters. If s<m, zero, proving every anchored kernel of support s<m vanishes.
If s=m, intersection consists only of permutation words. Select another t* for which e_i coordinates a_i of g_{t*} all nonzero. Each coordinate is a nonzero finite combination of real exponential monomials (nonzero by span), analytic on (1,∞); finitely many such functions cannot vanish everywhere on an interval (indeed eventually leading term nonzero). Choose t* large enough. Quotient by g_t* replaces e_m by −Σ_{j<m}(a_j/a_m)e_j. For permutation tensor Q, each output word has exactly one repeated e_j and no e_m, and exactly two preimages swapping positions of e_m and e_j. Its coefficient vanishes iff these two coefficients are opposites (a_j≠0). Thus Q alternates under transpositions exchanging label m and j, generating all permutations. At most one-dimensional alternating tensor space. Conversely Q=det(X_i^{j−1}) = Vandermonde spans this alternating tensor and is annihilated by tensor evaluation at only W=m−1 distinct nodes (pigeonhole). So exact 1D kernel. Anchor multiplication gives F_*; determinant of q×q Vandermonde on (X_1,...,X_m,1) expands into q! permutations, with omitted exponent of fixed value1 uniquely determined by full exponent tuple of X variables, hence no monomial collisions. Sign equal count by transposition. Substitution shows zero iff equal t^{w_i} or one equals1, completing exact single-bin repair. All arguments over reals and rational kernel F_* integral.
Corollary: for any fixed q≥2, uniform-in-n identifiability requires and suffices q−1 distinct positive menu weights (plus0). Sufficiency direct grid evaluations at fixed t>1 on q distinct nodes gives injective tensor interpolation (degree q−1). If fewer W≤q−2, use above F_* for alphabet W+2 contained in larger q and appropriate dimension. This does not imply minimal menu for every individual n when q>W+2; 2D classical switching gives different boundaries. General higher ranks n>m not solved.

## Exact failed assumption / signed weight menu
Strict same-sign positivity used to span g_t coefficient functions; can invert t for all negative but mixed signs can fail. C={−1,0,1}, W=2, q=4. g_t(X)=(X−t)(X−t^{-1})=X²−(t+t^{-1})X+1 spans only two-dimensional subspace. n=2 already ambiguity, earlier than positive frontier3. F=(x−1)(y−1)(x−y)(xy−1), per degree3. SymPy exact expansion and literal hist checked all 9 signed weight vectors: terms ((0,1),+1),((0,2),−1),((1,0),−1),((1,3),+1),((2,0),+1),((2,3),−1),((3,1),−1),((3,2),+1). 4-vs4 worlds. This is known 2D switching type, used as failure control not new theorem. A real-weight menu claim requires exact arithmetic; finite noise/rounded sums not covered. Histogram not mean; unweighted means only individual means, incapable of full recovery.

## Actual heldout data and native direct verification
UCI Bike Sharing dataset official https://archive.ics.uci.edu/dataset/275/bike+sharing+dataset, actual raw ZIP https://archive.ics.uci.edu/static/public/275/bike+sharing+dataset.zip. Native urllib fetched ZIP 279,992B SHA256 b70182d0d0508e9abbb79306ce5c0cec34869000f8220175ac83d11dbe845401; hour.csv 1,156,736B SHA256 e03de4ee4ef4dc376ac6e04bf829673c6269e8eba5c60fa121640fa2f829504f, 17,379 records, all cnt=casual+registered and datetime keys distinct. No logging or location data beyond hourly aggregate. Use three consecutive observed hours' casual rental counts (same units), values 0..3 only, no imputation. Predecl select for every lexicographic triple of distinct levels out of0..3 earliest actual datetime window with all three hours in same year and disjoint record IDs from earlier selected windows. Discovery 2011 and untouched year2012 both succeeded all24 windows, each72 distinct actual hour records, worlds each12 windows determined by Vandermonde permutations signs.
Exact row ID starts in lexicographic ordered patterns (012,013,021,023,031,032,102,103,120,123,130,132,201,203,210,213,230,231,301,302,310,312,320,321); each window consists start,start+1,start+2, timestamps verified independently by actual datetime keys:
2011: 90,98,6,238,454,695,158,1484,231,439,163,324,274,764,183,503,399,1270,67,686,296,724,1473,87.
2012: 8913,8933,9007,8937,8836,13871,8860,11206,8793,9001,9050,8986,8692,14783,8767,9759,15894,9269,9122,11471,9293,11111,9131,8883.
Signs for chosen convention + − − + + − − + + − − + + − − + + − − + + − − +. Native SQLite SQL GROUP BY exact weighted sum for every 27 w∈{0,1,2}^3 and both signs, both years; independent Python Counter over literal source vectors equals each result. All 108 histogram judgments pass. (Additional distinguishing SQL 4 hist.) Both years w=(1,2,3) plus histogram [(5,3),(8,2),(9,2),(10,2),(13,3)], minus [(4,1),(6,1),(7,4),(11,4),(12,1),(14,1)]. Single bin score4 already distinguishes 0 vs1, global proof says necessary extra max weight3, no real underlying population conclusion. 
Native direct matrix ranks exact mod101 (nonzero minor lower + theorem analytic upper): W1 q3 n1,2 ranks3,8; W2 q4 n1,2,3 ranks4,16,63; W3 q5 n1,2,3,4 ranks5,25,125,624; literal Vandermonde signs independent all W-grid directions and new weight vector first separation; primitive supports6,24,120 and mass3,12,60. Also unweighted rank for all r, q2,3,4 and n1..4:
q2 ranks [1,2];[1,3,4];[1,4,7,8];[1,5,11,15,16].
q3 [1,3];[1,5,8];[1,7,16,20];[1,9,27,43,48].
q4 [1,4];[1,7,12];[1,10,25,32];[1,13,43,71,80].
All exact native executed. Scripts adjacent proof-evolution-weighted-bike.py, proof-evolution-weighted-ranks.py, proof-evolution-unweighted-ranks.py, proof-evolution-weighted-signed-negative.py. Run python -B FILE in an authorized environment; source downloaded in memory, SQLite :memory:. No filesystem writes in author run.
Strong direct baseline is full histogram row generation and exact linear elimination; agrees, no speed benchmark. Real use hypothesis: blind aggregate release may hide temporal sequence correlation even if all weak weighted histories agree, single higher-resolution histogram bin at proven frontier repairs; not privacy guarantee or real physical sensor test. Freeze.

## Independent root audit
Confirmed anchored support split and tensor quotient kernel exactly; g_t span via strictly increasing highest exponents of elementary symmetric coefficient functions, positivity crucial. Basis-line intersection forces each letter; at frontier quotient by an all-nonzero new line forces alternating signs under all transpositions with one fixed label. Vandermonde times anchors exact primitive integer kernel; no monomial collisions because last exponent determined by rest, unique minimum weighted bin by strict rearrangement. Independently generated GF103 incidence rank for W1/2/3 at first dimension: 8,63,624 of 9,64,625, one additional scalar row at minimal new bin gives full rank9/64/625. Root independently downloaded exact UCI ZIP and hour.csv SHA both matched, 17,379 raw rows verified cnt=casual+registered and timestamp distinct; original reported starts are 1-based instant IDs (not array offsets). Direct raw query by instant/timestamp reconstructs both years' disjoint 72 actual records, all 27 weight-vector hist match and new (1,2,3) bins exactly same as author note, plus bin4 absent versus1. Actual constructed disjoint observations, no estimated population or deployments. Prior discrete tomography line-sum methods recognized, no historical priority/new speed. Exact theory and actual public data check scoped 4.8.

## Replay proof-evolution-weighted-bike.py
```python
import urllib.request,hashlib,zipfile,io,csv,datetime,itertools as it,sqlite3,collections
u="https://archive.ics.uci.edu/static/public/275/bike+sharing+dataset.zip"
b=urllib.request.urlopen(u,timeout=25).read();z=zipfile.ZipFile(io.BytesIO(b)); raw=z.read("hour.csv"); rows=list(csv.DictReader(io.StringIO(raw.decode())))
print("SOURCE",len(b),hashlib.sha256(b).hexdigest(),len(raw),hashlib.sha256(raw).hexdigest(),len(rows))
assert all(int(r["casual"])+int(r["registered"])==int(r["cnt"]) for r in rows)
def key(r):return datetime.datetime.fromisoformat(r["dteday"])+datetime.timedelta(hours=int(r["hr"]))
M={key(r):r for r in rows};assert len(M)==len(rows)
def sign(v):
 a=[*v,next(i for i in range(len(v)+1) if i not in v)]
 return (-1)**sum(a[i]>a[j] for i in range(len(a)) for j in range(i+1,len(a)))
con=sqlite3.connect(":memory:")
for year in [2011,2012]:
 C=collections.defaultdict(list)
 for t,r in sorted(M.items()):
  ts=[t+datetime.timedelta(hours=j) for j in range(3)]
  if t.year!=year or any(x.year!=year or x not in M for x in ts):continue
  v=tuple(int(M[x]["casual"]) for x in ts)
  if len(set(v))==3 and max(v)<=3:C[v].append((t,tuple(int(M[x]["instant"]) for x in ts)))
 used=set();W=[]
 for v in it.permutations(range(4),3):
  ok=next(((t,ii) for t,ii in C[v] if not used.intersection(ii)),None)
  if ok is None:
   print("MISSING",year,v,"candidate count",len(C[v]),"other found",len(W));break
  t,ii=ok;used.update(ii);W.append((v,sign(v),t.isoformat(),ii))
 else:
  print("YEAR",year,"windows",W)
  con.execute("DROP TABLE IF EXISTS T");con.execute("CREATE TABLE T(s int,x int,y int,z int)")
  con.executemany("INSERT INTO T VALUES (?,?,?,?)",[(s,*v) for v,s,_,_ in W])
  def hist(w,s):return con.execute("SELECT ?*x+?*y+?*z as v,count(*) FROM T WHERE s=? GROUP BY v ORDER BY v",(*w,s)).fetchall()
  for w in it.product(range(3),repeat=3):
   assert hist(w,1)==hist(w,-1)
   for s in (1,-1):
    assert hist(w,s)==sorted(collections.Counter(sum(a*b for a,b in zip(w,v)) for v,t,_,_ in W if t==s).items())
  p,m=hist((1,2,3),1),hist((1,2,3),-1);assert p!=m
  print("HIST PASS",year,"54 direct SQL",p,m)

```

## Replay proof-evolution-weighted-ranks.py
```python
import numpy as np,itertools as it
for W in range(1,4):
 q=W+2
 for n in range(1,W+2):
  X=np.array(list(it.product(range(q),repeat=n)),dtype=np.int64);N=len(X); B={}
  for w in it.product(range(W+1),repeat=n):
   s=X@w
   for j in np.unique(s):
    a=(s==j).astype(np.int64)
    for i,b in B.items():
     if a[i]:a=(a-a[i]*b)%101
    k=np.flatnonzero(a)
    if len(k):
     i=int(k[0]);B[i]=a*pow(int(a[i]),-1,101)%101
   if len(B)==N:break
  want=N-int(n==W+1)
  assert len(B)==want,(W,n,len(B),want)
  print("RANK",W,q,n,len(B),N,flush=True)
  if n==W+1:
   f=np.zeros(N,dtype=np.int64)
   for v in it.permutations(range(q),n):
    a=(*v,next(j for j in range(q) if j not in v))
    k=sum(a[i]>a[j] for i in range(q) for j in range(i+1,q))
    ix=sum(x*q**(n-1-i) for i,x in enumerate(v));f[ix]=(-1)**k
   for w in it.product(range(W+1),repeat=n):
    s=X@w
    assert all(np.sum(f[s==j])==0 for j in np.unique(s))
   w=np.arange(1,n+1);s=X@w
   assert any(np.sum(f[s==j])!=0 for j in np.unique(s))
   print("ATOM",W,np.count_nonzero(f),np.sum(f[f>0]),"first",tuple(w),flush=True)

```

## Replay proof-evolution-unweighted-ranks.py
```python
import numpy as np,itertools as it,math
for q in (2,3,4):
 for n in range(1,5):
  X=np.array(list(it.product(range(q),repeat=n)),dtype=np.int64);N=len(X);B={};R=[]
  for r in range(n+1):
   for S in it.combinations(range(n),r):
    s=np.sum(X[:,S],axis=1) if len(S) else np.zeros(N,dtype=np.int64)
    for j in np.unique(s):
     a=(s==j).astype(np.int64)
     for i,b in B.items():
      if a[i]:a=(a-a[i]*b)%101
     k=np.flatnonzero(a)
     if len(k):
      i=int(k[0]);B[i]=a*pow(int(a[i]),-1,101)%101
   assert len(B)==sum(math.comb(n,s)*(1+(q-2)*s) for s in range(r+1))
   R.append(len(B))
  print(q,n,R)
```

## Replay proof-evolution-weighted-signed-negative.py
```python
import sympy as s,itertools as it,collections
x,y=s.symbols("x y");F=s.Poly((x-1)*(y-1)*(x-y)*(x*y-1),x,y)
a=dict(F.terms());print("SIGNED NEG",len(a),sum(c for c in a.values() if c>0),sorted(a.items()))
for w in it.product([-1,0,1],repeat=2):
 H=collections.Counter()
 for v,c in a.items():H[sum(i*j for i,j in zip(v,w))]+=int(c)
 assert all(z==0 for z in H.values())
print("all9 pass")
```
