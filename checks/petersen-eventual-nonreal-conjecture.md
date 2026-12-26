# Eventual non-real-rootedness of generalized Petersen independence polynomials

**Research note, 26 December 2026.** This is an exact mathematical proof candidate with computational certificates, not a peer-reviewed or formalized theorem. Historical priority is not asserted. It addresses the **revised eventual** conjecture in Pandey's manuscript, not the earlier parity conjecture (already refuted).

## Statement and attribution

For integers n≥3 and 1≤k<n/2 let GP(n,k) have vertices U_i,V_i modulo n, edges U_iU_(i+1), V_iV_(i+k), U_iV_i. Its independence polynomial is I_(n,k)(x)=Σ_S x^|S| over independent sets.

For each fixed k≥1, this polynomial has a nonreal zero for all sufficiently large n. The table gives sufficient thresholds; only the first two thresholds are asserted least.

| k | sufficient n |
|---|---:|
| 1 | 4 |
| 2 | 14 (prior: Yang) |
| 3 | 64 |
| 4 | 125 |
| 5 | 81 |
| 6 | 151 |
| 7 | 113 |
| 8 | 161 |
| 9 | 163 |
| 10 | 181 |
| 11 | 199 |
| 12 | 217 |
| 13 | 235 |
| 14 | 253 |
| 15 | 271 |
| ≥16 | 15k+2 |

Pandey's revised manuscript [1, §4] asks eventual non-real-rootedness for every fixed positive k. The k=2 case is the prior exact result of Mingyu Yang [2], which classifies the six real-rooted instances n=5,6,7,8,12,13 in the standard domain n≥5. A separate exact replay of the prior characteristic-polynomial recurrence, five residue-class continuations and 112 finite cases confirmed that result. We credit it as prior work; the accompanying code verifies the remaining cases of our argument. The earlier parity conjecture was separately refuted [3]. No earlier *all-k eventual* proof was identified in targeted source searches, which do not establish priority.

## 1. Hankel obstruction and connected-cluster expansion

For P(0)=1 set t_r(P)=(-1)^(r+1) r [x^r] log P. Factoring P gives t_r=Σ_j (-1/α_j)^r, where α_j are its zeros with multiplicity. If all zeros are real, the even-shift Hankel matrix H=(t_(i+j+2))_(0≤i,j<h) is positive semidefinite, being a sum of real rank-one matrices. If P has nonnegative coefficients, real zeros must be strictly negative and shift 1 is PSD as well. A negative determinant or negative quadratic form certifies a nonreal zero. For f_j=[x^j]P, the Newton recurrence
t_r=(-1)^(r+1)r f_r + Σ_(j=1)^(r−1) (-1)^(j+1) f_j t_(r−j)
computes exact moments.

For any graph let χ(v,w)=1 if v=w or v,w are adjacent, zero otherwise. Expanding the independent-set identity
I_G = Σ_r x^r/r! Σ_(v∈V^r) ∏_(i<j)(1−χ(v_i,v_j))
and grouping labelled graphs by connected components gives
[x^r]log I_G = (1/r!) Σ_(v∈V^r) Σ_(F connected simple on [r]) (−1)^|E(F)| ∏_(ij∈E(F))χ(v_i,v_j).
This follows directly from the exponential formula because terms factor over connected components, including singletons. Repeated tuple vertices are allowed; only edges of F impose incompatibility. In an infinite translation-invariant two-layer graph define q_r by the same finite weighted sum, fixing the cell of tuple label 1 at the origin and summing its U/V choice, with factor (−1)^(r+1)r/r!. A finite periodic graph has normalized t_r/n given by this rooted cell sum.

## 2. Local strip moments and formal transfer eigenpair

Let X_k be the infinite integer-cell strip, U edges of displacement ±1, V edges ±k, spokes at equal cells. GP is its quotient modulo n. Given a connected F-map into GP, fix the first cell lift, then lift along a spanning tree using the unique displacements (zero for equality or spokes). Consistency is equivalent to zero accumulated displacement on every simple F-cycle. If n>kr, such displacements have magnitude at most kr<n and are divisible by n, hence zero. Conversely each rooted X_k map projects uniquely into the corresponding rooted GP map. No constraint is imposed on nonedges of F. Thus t_r(I_(n,k))=n q_r(X_k) for n>kr.

Use a memory state with bit 0 the previous U and bits 1..k the previous k V selections, oldest bit k. Next cell is empty, U, or V; U cannot follow selected U, V cannot be selected at distance k from selected V, and the spoke prevents both. Weight the *newly selected* cell by x. For n>2k the closed length-n paths of this transfer T(x) correspond one-to-one to independent assignments by shift consistency and fixed position 0. Therefore I_(n,k)=tr(T^n). Write T=T0+xT1 with source states as columns. The empty transition sends s to ((s & (2^k−2)) << 1), hence T0^k w=e0 Σ_s w_s.

Over integer formal power series solve λ=1+Σ L_h x^h and v=e0+Σ v_h x^h, with Σv=1. Degree h gives
L_h=1ᵀT1 v_(h−1),
(I−T0)v_h=T1v_(h−1)−Σ_(j=1)^h L_j v_(h−j).
The right side has sum zero; the inverse is Σ_(j=0)^(k−1)T0^j on that subspace, so this explicitly constructs integer coefficients. In the formal basis v and the remaining coordinate vectors the operator is block upper triangular with diagonal λ,B; basis constant term is identity. Modulo x, B0^k=0, hence tr(T^n)=λ^n+O(x^floor(n/k)). For arbitrarily large n this proves q_r(X_k)=(−1)^(r+1)r[x^r]log λ. Locality transfers the result to every n>kr.

Exact determinants of the indicated shifted local Hankel matrices are:

|k|highest moment R|shift|size|determinant|
|---:|---:|---:|---:|---:|
|3|21|1|11|−644319527426885443455954264|
|4|31|1|16|−30716349134261517164771511286336483151322435574191859616|
|5|16|2|8|−149716113136856860|
|6|25|1|13|−935582482816732682514708157289884153187|
|7|16|2|8|−28626090800876400|
|8|20|2|10|−62222137385648979599298609|
|9|18|2|9|−5402886105034192750336|
|10|18|2|9|−1310434247180086691728|
|11|18|2|9|−3560475618544117143040|
|12|18|2|9|−2474966653205523907328|
|13|18|2|9|−2940454763166627938304|
|14|18|2|9|−2785156758223962407936|
|15|18|2|9|−2822278018178466455552|

All are strictly negative. Scaling localized moments by n does not change the obstruction. The table establishes the corresponding thresholds kR+1.

## 3. A uniform certificate for k≥16

Let X∞ be the split square lattice, cells (x,y)∈Z², U connected horizontally, V vertically, U↔V at each cell. Map (x,y)↦x+ky to X_k. A simple incompatibility cycle with nonzero coordinate displacements a,b needs ≥|a| horizontal, ≥|b| vertical and at least two spokes when both are nonzero. A nonzero winding in X_k would require a+kb=0, hence at least k+3 edges. Thus q_r(X_k)=q_r(X∞) for r≤18 and k≥16.

For the open a×b split lattice let M_r(a,b)=t_r(I_(a,b)). Sum anchored shapes of bounding box w×h to define B_r(w,h), with same prefactor as above. Translation invariance gives
M_r(a,b)=Σ (a−w+1)_+(b−h+1)_+ B_r(w,h).
A spanning tree of r labels requires at least w−1 horizontal and h−1 vertical edges, so w+h≤r+1. Taking second backward finite differences in both rectangle dimensions isolates B_r. Hence
q_r(X∞)=Σ_(a,b≥1,a+b≤r+1) Σ_(i,j=0..2) d_i d_j M_r(a−i,b−j), d=(1,−2,1),
where nonpositive dimensions contribute zero. This is an exact finite formula.

To obtain the rectangle polynomial, a row selects V mask v and U mask u with u&v=0 and no consecutive U bits. Let F_v=Σ_u x^(pop(u)+pop(v)). Consecutive V masks must be disjoint, so row DP is dp_new(v)=F_v Σ_(w⊆complement(v)) dp_old(w), initialized at dp(0)=1. Sum final states. Truncation to degree18 and rectangle transposition give 90 rectangles. Two independent implementations agree. The exact q_1…q_18 are
2,8,38,196,1062,5948,34120,199308,1180910,7077428,42816226,261058900,1602286948,9890042408,61344857778,382127556364,2389266305262,14988563724932.
The shift2 H9 determinant is −2818008330711433625600. An exact quadratic witness is
c=(465603931487931991,−1744182226434149153,2433627378645842959,−1721159339887413577,693672325023812364,−166260897049431251,23459753509253119,−1799702556550776,57911342597559).
Then Hc=(0,…,0,−687990315115096100) and cᵀHc=−39842442842432904319827910419900. This gives n>18k immediately.

## 4. The stronger uniform bound n≥15k+2

For k≥16,n>15k+1,r≤18, a nontrivial simple-cycle winding in GP satisfies a+kb≡0 mod n. If a,b≠0, |a|+|b|≤16, so |a+kb|≤15k+1<n, and it cannot equal zero (would require |a|+|b|≥k+1). If b=0, |a|≤18<n gives a=0. If a=0,b≠0, then n divides kb with 1≤|b|≤18 and |b|k<2n; thus n=mk, m=16,17,18. Outside these three arithmetic families all connected F maps lift to the plane. For those three, lift to the cylinder with y modulo m and x unrestricted: every closed displacement has a=0 and b divisible by m, so the normalized GP moments equal those of the cylinder.

For width a let M_cyc(a,m) be the cylinder moment and D_r(a)=M_cyc(a,m)/m−[M_open(a,19)−M_open(a,18)]. The bracket counts the width-a infinite strip per y-translation exactly because bounding-box height≤r≤18; liftable cylinder shapes cancel with their rooted strip lifts. Each remaining map has a simple F-cycle winding in y, using ≥m vertical steps. Extend that cycle with a forest spanning remaining labels, total r edges. At most r−m horizontal edges remain, hence x-width≤r−m+1≤3. Therefore the first width difference D_r(4)−D_r(3) exactly equals the per-cell cylinder excess over plane q_r; D_r(5)−D_r(4) is an independent boundary control. Compute periodic row DP by tracing across row masks. All divisions by m are exact, both width differences coincide. Exact corrections, zero below m:

|m|correction degrees m..18|new H9 shift 2 determinant|
|---:|---|---:|
|16|−1,−51,−1431|−2825658334385575732224|
|17|−1,−54|−2816074327151722628096|
|18|−1|−2818245535570713227264|

All determinants are negative, covering the only nonplanar lift cases. This proves n≥15k+2 for every k≥16.

## 5. Prisms k=1

Three column states 0,U,V have transfer eigenvalue −x on the antisymmetric U,V subspace. The other two satisfy λ²−(1+x)λ−x=0 from the symmetric block. At x=−1+3y these three branches have simple nonzero constants 1,i,−i, each of fourth power1. Thus for each n residue modulo4 the coefficient [y^j] of the trace is polynomial in n of degree≤j by the binomial expansion of α^n(1+O(y))^n. The constant P_n(−1)=3,1,−1,1 on residues 0,1,2,3, so normalized shift P_n(−1+3y)/P_n(−1) has the same degree bound. Newton recurrence gives t_j degree≤j. Shift2 Hankel determinant of size h has degree≤h(h+1) by expanding permutations. Real-rootedness of original polynomial would imply real nonzero roots of normalized shifted polynomial and PSD shifted2 Hankel, irrespective of root sign.

For b=4,5,6,7 and h=2,2,4,3, respectively, compute D(m)=det H_h at n=b+4m. Root checker uses actual three-state circular transfer with truncated shifted powers, not numerical roots. The first determinants are −6336, −656100, −610590063509003520, −10412077102560. Every forward difference Δ^jD(0) up to the proven degree h(h+1) is strictly negative and the next difference is zero. Newton polynomial expansion D(m)=Σ_j binom(m,j) Δ^jD(0) gives negativity for all integers m≥0. This covers every n≥4. The n=3 independence polynomial is 1+6x+6x², real-rooted, so N(1)=4.

We explicitly credit Yang's prior shift-and-residue continuation method [2]. The proof of k=1 uses the above direct 3-state transfer and finite certificate, while Yang's theorem supplies k=2 independently.

## 6. Verification, conclusion and limitations

Run the accompanying [verify.js](../checks/petersen-eventual-nonreal-verify.js) with Node.js (BigInt; no third-party packages). It verifies exact finite arithmetic: 13 strip certificates, 90 grid rectangles, 3 cylinder cases, 4 prism residues, and the integer quadratic witness. Actual output: {"strip":13,"grid":90,"cylinders":3,"prismResidues":4,"ALL_PASS":true}. The verifier checks finite ingredients, with all infinite extrapolations justified by explicit analytic arguments above rather than numerical sampling. The complete claim uses Yang's prior k=2 theorem as cited.

This supplies a proof candidate for the revised eventual conjecture, not the original parity claim. Exact finite exceptions and least thresholds for k≥3 remain open here. We do not assert external peer review, formal Lean certification, or worldwide novelty. Independent mathematical review is encouraged.

[1] R. Pandey, *Root Geometry in Independence Polynomials of Generalized Petersen Graphs*, revised §4: https://raw.githubusercontent.com/Rohan-Pandey1729/polynomial-independence/main/paper/main.tex ; original arXiv:2601.03293v1.

[2] M. Yang, *Real-rooted independence polynomials of the generalized Petersen graphs GP(n,2)*, v1.1, 2 December 2026, Theorem 1. https://petrial-and-cycle-snakes.light-heron-3721.chatgpt.site/petersen/revised/note.pdf ; public checker and date https://github.com/Rohan-Pandey1729/polynomial-independence/pull/2 .

[3] Prior counterexample to the original parity version: https://github.com/Rohan-Pandey1729/polynomial-independence/issues/1 .
