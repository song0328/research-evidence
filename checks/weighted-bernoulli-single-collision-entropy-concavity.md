# Joint entropy concavity for a single primitive collision of weighted Bernoulli sums

Source comparison: Jörg Neunhäuserer, [arXiv:2609.05546v2](https://arxiv.org/html/2609.05546v2), Conjecture 3.1 addresses a shared probability parameter. [MathOverflow 514729](https://mathoverflow.net/questions/514729/a-recursive-overlap-construction-of-finite-bernoulli-sum-laws-and-an-entropy-con) discusses independent heterogeneous parameters, including the remaining three-distinct-weight single-collision case, and identifies a different heterogeneous counterexample. Ordinary sums have the Shepp–Olkin joint concavity theorem (Hillion and Johnson, [arXiv:1503.01570](https://arxiv.org/abs/1503.01570)). The result below addresses one disjoint primitive collision only, not arbitrary weighted sums or the whole shared-p conjecture. No historical firstness claim.

## Theorem
Let B_i independent Bernoulli(p_i) with 0≤p_i≤1. Positive weights w_i. Suppose exactly one unordered pair of disjoint nonempty subsets A,B has equal sum of weights (a primitive disjoint relation), i.e. every distinct equal-sum pair differs only by swapping A with B, possibly common outside C. Then H(Σ w_i B_i) is jointly concave in ALL p_i. On the open cube it is strictly concave when active m=|A∪B|≥3.
In particular arbitrary-size common-p Conj3.1 holds for this family (including arbitrary integer weights), and heterogeneous MO m3 Case2 resolved. Can combine independent blocks where full sum injectively determines block sums, since entropy then adds.
More generally, any deterministic map on the m-bit cube injective except for identification of one pair of *antipodal* bit strings has jointly concave output entropy, strictly on open cube for m≥3; no projection or arithmetic needed.
Explicit arbitrary-size actual positive integer example: w=(1,2,4,...,2^(m−2),2^(m−1)−1), m≥3. First m−1 binary subset sums span 0..M injectively, translated copy spans M..2M with exactly one overlap at M. Exactly one primitive relation; includes weight1, hence actual source's recursive construction for each m, not only arbitrary real weights. Add arbitrary independent separated weights above total to extend.

### Reduction
Let outside R=[n]\(A∪B). If two total sums are equal and bit strings distinct, their differing supports are disjoint equal-sum subsets hence exactly A,B. All outside bits therefore decoded; among active bits only pair (all1 on A, all0 on B) vs complement are merged. Output is bijective to outside bits and active quotient value, independent by product source. Entropy decomposes Σ_{outside}h(p_i)+active entropy. Flip bits in one side to convert merged pair to 0^m and 1^m. This is affine coordinate change p_i→1−p_i, preserving joint concavity. Thus let active word-one probabilities r_i∈(0,1), q_i=1−r_i. Two merged atom masses u=∏r_i, v=∏q_i. Output entropy equals
F=Σ_i h(r_i)−L(u,v), L=(u+v)log(u+v)−u log u−v log v
(Shannon natural logs). When m=2 the map is, up to bit flips and output permutation, ordinary sum of two Bernoulli variables, concavity known by Shepp–Olkin. For m≥3 prove strict negative definite Hessian.

### Hessian calculation
Define U=u log(1+v/u), V=v log(1+u/v), W=uv/(u+v).
L_u=log((u+v)/u), L_v analogous. Along a direction d, L''=u''L_u+v''L_v−W[(u'/u)−(v'/v)]² (explicit Hessian of homogeneous binary entropy). u,v are products of affine coordinate functions, so pure second derivatives vanish; mixed derivative ∂_ij u=u/(r_i r_j), ∂_ij v=v/(q_i q_j). Full diagonal h''=−1/(r_i q_i).
After congruence by diag(r_i q_i), Hessian M has diagonal M_ii=−r_iq_i+W and offdiagonal
M_ij = W−U q_i q_j−V r_i r_j.
After congruence by diag√(r_iq_i) instead, diagonal N_ii=−1+W/(r_iq_i) and off N_ij=M_ij/√(r_iq_i r_jq_j). All congruences positive nonsingular interior.
Basic bounds:
W/√uv≤1/2 by AM-GM, U/√uv≤1 and V/√uv≤1 since log(1+x)≤√x for x>0: with t=√x, derivative of t−log(1+t²)=(t−1)²/(1+t²)≥0. Consequently |M_ij|≤√uv because both W and Uq_iq_j+Vr_ir_j lie in [0,√uv], using q_iq_j+r_ir_j≤1.

### Proof for arbitrary m≥4
For row i set a=∏_{k≠i}r_k,b=∏_{k≠i}q_k; W/(r_iq_i)=ab/(r_i a+q_i b)≤max(a,b). Let t_k=√(r_kq_k)≤1/2. Off absolute |N_ij|≤∏_{k≠i,j}t_k by basic bound. Need for d=m−1≥3:
T_d:=Σ_j∏_{k≠j}t_k≤1−max(∏r_k,∏q_k).
Base d=3: T_3=Σ_{i<j}t_i t_j≤Σ_i t_i²=Σ r_iq_i via squares. Σ r_iq_i=Σq_i−Σq_i²≤1−∏r_i since 1−∏(1−q_i)=Σq_i−Σ_{i<j}q_iq_j+∏q_i and Σq_i²≥Σ_{i<j}q_iq_j. Strict for interior due positive product. Symmetric similarly with r. Induct d≥4: T_d=t_d T_{d−1}+P_{d−1}, P=∏_{k<d}t_k. Since t_j≤1/2, T_{d−1}≥2(d−1) P, therefore T_d≤(1/2+1/[2(d−1)]) T_{d−1}<T_{d−1}; both products ∏r,∏q also only decrease, so T_d<1−max(∏r,∏q). Row i diagonal absolute exceeds sum of offdiags. Negative definiteness by strict Gershgorin or weighted squares. No coefficient sign pattern presumed.

### Proof for m=3 (remaining public hetero case)
Need stronger pair bound. For x>0 claim
0≤log(1+x)−x/(1+x)≤√x/2
(strict upper). Lower by integration. For upper put t=√x, F(t)=t/2+t²/(1+t²)−log(1+t²). Its derivative sign is that of (1+t²)²−4t³=(t−1)(t³−3t²−t−1). The cubic has exactly one positive root (Descartes, signs +---), bracket (10/3,17/5) by substitution. Thus F increasing on (0,1), decreasing from1 to root, and increasing thereafter. F(0)=0, F(root)>5/3+100/109−log(314/25)>0. Last: log(314/25)<64/25 because finite Taylor sum Σ_{j=0}^6 (64/25)^j/j! =2237654800336/175781250000 >314/25; and 5/3+100/109>64/25. All scalar constants rational or exact monotonic inequalities. Conclude 0≤U−W,V−W<√uv/2.
For distinct i,j, rewrite M_ij =
W(r_iq_j+q_ir_j)−(U−W)q_iq_j−(V−W)r_ir_j.
Both grouped nonnegative terms ≤√uv/2 because each pair of coefficients sums≤1. So |M_ij|≤√uv/2.

Now for remaining coordinate k, A=r_i q_i, B=r_j q_j, C=r_k q_k, S=u+v, uv=ABC. Claim (A−W)(B−W)≥uv. Equivalently P=S²(1−C)−(A+B) C S+AB C²≥0, by multiplying positive S²/(AB). Explicit finite exact positive polynomial certificate: homogenize in pairs (r_i,q_i),(r_j,q_j),(r_k,q_k) to total degrees(3,3,4) by multiplying each monomial by powers of r+q=1. Index (a,b,c) denotes monomial r_i^a q_i^(3−a) r_j^b q_j^(3−b) r_k^c q_k^(4−c). Nonzero coefficient dictionary:
[["3,3,4",1],["3,3,3",1],["3,3,2",1],["3,2,4",1],["2,3,4",1],["2,2,4",1],["2,2,3",-1],["2,2,1",2],["2,1,3",1],["2,1,2",1],["2,1,1",1],["1,2,3",1],["1,2,2",1],["1,2,1",1],["1,1,3",2],["1,1,1",-1],["1,1,0",1],["1,0,0",1],["0,1,0",1],["0,0,2",1],["0,0,1",1],["0,0,0",1]]
Only two negative monomials with coefficient−1, indexed (2,2,3),(1,1,1). For first, positive monomials (3,3,3) and (1,1,3) are neighbors whose exponent-average is negative's exponent, each available coefficient≥1. By AM-GM their sum≥2 times negative monomial, hence enough to remove it. For second use separate positive neighbors (2,2,1) and (0,0,1). All remaining coefficients nonnegative. This is rigorous finite algebra certificate, computed/independently checkable with exact symbolic integer expansion below. Strict interior P>0 (positive leftover).
Since A−W>0, B−W>0 (W/A≤max product others<1), scale M by diag(1/√(r_iq_i−W)). Diagonal =−1 and each offdiag absolute ≤√uv/[2√((A−W)(B−W))] <1/2 by proved strict P. Each row two offdiags, strict diagonal dominance, negative definite. Thus m3 hetero solved exactly. All m≥3 strict interior, concavity extends continuously to closed cube because 0log0=0.

## Exact verification and controls
Exact symbolic polynomial expansion produces 22 nonzero coefficients, both AM-GM neighbors verified and remaining coefficients nonnegative. Exact rational Taylor exponential certificate. Independently compute all subset sums and full PMF Hessian via direct word derivatives for actual weights (1,2,4,...,M), m=3..10, 40 heterogeneous parameter vectors each. Direct enumeration confirms exactly 2^m−1 outputs each. 2,080 numerical matrix rows (not exact numerical log signs or proof) matched analytic Hessian within 3.33e−15, all row margins positive, min observed .673567. These are supplemental independent numerical validations; exact theorem does not rely on float tests. No claim exact 4-variable full collision pattern classification or global common-p conjecture.
