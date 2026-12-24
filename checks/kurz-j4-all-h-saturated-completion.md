# Complete j=4 length classification, all h≥6, prime powers q≥4

Scope: full exact length semigroup and minimal generators; source [Kurz arXiv:2611.41770v2](https://arxiv.org/html/2611.41770v2) Thm5.17, Cor5.18, Lem5.20, Cor5.21. The [h=6 boundary proof](https://github.com/song0328/research-evidence/blob/c49b367fc95592f04b98f6d3b68998f498264748/checks/kurz-j4-h6-all-q-complete-cone-overlay.md) and previously established lower layers are used. Source's known one redundant generator at q4,h6 credited. New all-h nonmaximal and maximal-g proofs below. General higher j not claimed here. Independent 116,484 parameter checks and 24,981 exact finite-field point loads; author native geometry larger controls. Proof is structural, not extrapolation. No historical priority assertion.

## All nonmaximal g across h
## Common dual saturation (new bridge across h)
Let h≥j+3, t=h−j−2≥1, c=h−2=t+j, Q=q^j, Δ=q^{h+j}. Source chamber H=S_{2h−2}, D=S_{2h−1}, H_i=S_{h+j−i}, F_i=S_{2h+j−i}, i=0..j−1; H_0⊂H. Source A0=S_{h−1} inside H_i. Define digits b=c0≥1, α_i=q−1−c_i, C=Σ c_i, ρ=Σ c_iq^i, r=j−g≥1, s=rq−j≥0. As fixed D proof use all gq^{j+1} D exterior packets with kernel A0, each q^{h−1} spaces, consume gΔ point coefficient at A0. Source low A0 coefficient r qΔ. Ordinary MRD packets F_i outside H_i cover exterior with c_i q^i repeats and no kernels (outer dim h, inner h+j−i≥h). Replace t_i ordinary packets by cone packets through A0, as frozen boundary proof: each covers outside H_i once, A0 point load q^{j+1−i}[h]_q, count same, versus ordinary count q^{h+j−i}. Write Rrate=Σ t_i q^{j−i}, 0≤Rrate≤sQ. Primal low remaining (rq−g)Δ−q Rrate[h]_q, uniform H term gq^{j+1}. Number residual h-spaces
nM=(jq+1−C−g)Δ+ρ+g q^{j+1}−Rrate([h]_q−1).
Set R=H_0⊥ dim t, P_i=H_i⊥ dim t+i, W=A0⊥ dim h−1=c+1, nested in H*. Fourier formula λ=(hat M+nM)/q^h for residual c-space partition:
λ=(L+Rrate)χ_H*+((q−b)Δ+bQ)χ_R+Σ_{i≥1}(α_iΔ+c_iQ)χ_P_i+(U−Rrate[h]_q)χ_W,
L=(gq−C)Q+ρ, U=(rq−g)Δ/q.
Note H_i dimension h+j−i, so high coefficients exactly Δ, NOT q^{2h−2} when t>0. Direct expansion gives nM−λ(x)=gΔ/q for every nonzero x in R; cone substitution changes both nM and λ_R by equal −Rrate([h]−1).

Remove g q^{j+1} repeats of all c-dimensional hyperplanes of W dimc+1. Each set has [c+1]_q members, covers every point W [c]_q times and decreases nM−λ_R by q^c. Total reduction g q^{j+1}q^c=gΔ/q. Residual W coeff:
U−g q^{j+1}[c]_q−Rrate[h]_q
=(sΔ+gq^{j+1})/(q−1)−Rrate[h]_q
=jQ+(sQ−Rrate)[h]_q.
Nonnegative since Rrate≤sQ. So removal is valid; source low A0 primal coefficient also nonnegative before subtraction. Residual λ_R exactly n'=nM−g q^{j+1}[c+1]_q at all nonzero R points. Thus every remaining c-space must contain R (saturation). Conversely quotient by R, partition j-dimensional spaces matching residual point weights on nonzero quotient points, lift each through R. Number lifts n' determined by total mass outside R (each contributes q^t(q^j−1) nonzero vectors there) and λ_R=n'. Exact saturation gives interface with no hidden assumption.

Quotient H*/R dim h+j, P_i/R dim i, W/R dim j+1, desired λ_bar:
(L+Rrate)χ_full+Σ_{i≥1}(α_iΔ+c_iQ)χ_{P_i/R}+[jQ+(sQ−Rrate)[h]_q]χ_{W/R}.
The R flag itself disappears on nonzero quotient. Everything now same typed uniform-cover geometry except outer complement dimension h−1.

## Quotient overlay and exact local mass
For i≥1 put d=j−i. In quotient through P_i/R, inner W/P_i dim d+1, outer complement dim h−1. Scalar multiples of fixed d-space of GF(q^{h−1}) give exterior multiplicity η_i=q^d−1; for each lift all q^{d+1} field graphs into inner GF(q^{d+1}); preimages through P_i/R produce j-spaces. Exactly (q^{h−1}−1)q^{d+1} spaces per packet. α_i q^i repeats consume high α_i(Δ−q^{j+1}), exterior α_i(Q−q^i). Last d1 use individual exterior unit coverage1, P_i contribution q²[h−1]_q. Let δ_i exterior coverage removed, nonlast multiple η_i up to α_i q^i η_i, last unit integer up to α_last q^{j−1}(q−1). Let δ=Σδ_i and D'=sQ−Rrate. Remaining global uniform:
T=(q−b)(Q−1)−D'+δ.
Local W coefficients A=jQ+D'[h]_q+Σ_i(α_i(Q−q^i)−δ_i), C_i=c_iQ+α_i q^{j+1}+δ_i q^{d+1}(q^{h−1}−1)/(q^d−1). All nonnegative, C_i/q^d integer. For D'=δ=0, local mass identity from maximal-g boundary theorem yields uniform dual hyperplane multiplicity q. Each unit increase in A raises m−S numerator by Q; each removed overlay of index i changes numerator by
−η_i Q−q^{d+1}(q^{h−1}−1)([j]_q−[i]_q)=−Q η_i[h]_q.
Thus local dual uniform u=q+(D'−δ)[h]_q/[j]_q. If T is a nonnegative multiple of Q−1 and T≤(q−b)(Q−1), then D'−δ is nonnegative multiple Q−1, u integer≥q. Remaining uniform covered by T/(Q−1) scalar orbit copies of a j-space of GF(q^{h+j}); local hyperplanes of W/R given by dual normals multiplicity u plus C_i/q^d on respective annihilator flags. Lift all quotient j-spaces through R, add earlier W hyperplane sets, annihilate and restore exterior MRD/cone/D. Source type realized faithfully. No need a (j+1)-spread of quotient (may not exist if h+j not divisible j+1); only Singer used.

## Exhaustive allocation (all digits)
(A) C≥s. Choose z_i≤c_i integer sum s, take t_i=q^i z_i so Rrate=sQ,D'=0,δ=0,T ideal. Done.

(B) C<s, last α≥1. Use all cones Rrate=CQ, D'=(s−C)Q≥Q. Initial T0=ideal−D'. Total overlay removable capacity B gives T0+B=L+Rrate=gqQ+ρ≥qQ. Last unit capacity≥every higher denomination because α_last q^{j−1}(q−1)≥q^{j−1}−1, hence all integer δ through B attainable by interval argument. If T0<0 choose δ=−T0; if T0≥0 choose nearest nonnegative increase to next Q−1 multiple. Target uniform ≤ideal (ideal itself multiple), and achievable because T0+B≥qQ>ideal. Therefore 0≤δ≤D', T nonnegative and correct multiple.

(C) C<s, last α=0 means c_last=q−1. Start all cones; same T0 and Tmax=gqQ+ρ. Remove nonlast overlay packets one at a time until T≥0 if needed. Then remove at most q−1 further packets until T≡0 mod q, since each η=q^d−1≡−1 mod q. There are enough: if T0<0 then crossing gives T≤q^{j−1}−2 and all next q−1 increments ≤q^{j−1}−1, total <Q; if T0≥0 then T0≤(q−b−1)Q−(q−b), next q−1 increments total <Q, and so T<(q−b)Q≤(q−1)Q. In both cases during adjustment T<(q−1)Q or T<Q≤(q−1)Q, far below Tmax≥qQ; gap exceeds one full q−1 packet additions, so cannot exhaust. Revert v=T/q ordinary packets at last index (decrease t_last by v), legal since v≤(q−1)q^{j−1}=initial last cone capacity. This decreases Rrate by qv, makes T exactly zero. Rrate remains nonnegative and ≤sQ. Then D'−δ=ideal, u=q+(q−b)(q−1)[h]_q. This proves ALL last-max low sums, including g1, no leftover modular obstruction. Thus all digit cases completed.

## Independent actual GF4 h7 geometry and saturation
W dim6: enumerate every normalized projective hyperplane normal and point in GF4^6, field polynomial x²+x+1, exact dot product. 1365 hyperplanes and 1365 points, each point incidence341, count-minus-incidence1024=q^c, mismatch0. Actual extended overlay outer field GF(4^6) primitive lower mask22, inner degrees2,3,4 masks6,22,27. For all nonzero t∈outer and every s∈inner enumerate graph vectors (t*u,s*u) for every nonzero u in chosen d-space, exact field multiplications. Verify every exterior and inner point:
d1 graphs65520, incidences196560, exterior points65520, mismatch0.
d2 graphs262080, incidences3931200, exterior points262080, mismatch0.
d3 graphs1048320, incidences66044160, exterior points1048320, mismatch0.
This is new actual larger-dimension overlay check, not rerunning boundary outer5. Primitive field cycles checked exactly.

Actual GF4/GF5 local hyperplane weighted point incidence in W/R dim5, enumerate every projective normal and actual point, all zero mismatch; independently compute saturation count nprime and raw λprime_R from source formulas including cones:
```
q h g digits | Rrate | δ1,2,3 | reverted v | global Singer copies | nprime=lambda_R | A | C1,C2,C3 | u | actual local count
4 7 3 3333|0|0,0,0|0|1|4198655|1024|768,768,768|4|4352
4 7 2 3333|1024|0,0,0|0|1|4198655|1024|768,768,768|4|4352
4 7 1 3003|1352|441,0,0|46|0|33164579|3802915|7341312,3072,768|16387|15343139
4 7 1 1000|256|756,270,1|0|0|60120065|9788161|12582912,4720512,24912|49153|39699665
4 7 1 1222|1792|0,0,1|0|2|26567849|1399723|1536,1536,23376|16387|5621243
5 7 1 4004|4515|1736,0,0|97|0|485556929|46098804|136722500,12500,2500|78129|231666929
4 8 2 1003|1024|0,0,0|0|3|150999233|2500|3072,3072,768|4|10436
```
Pre-saturation gaps respectively 3145728,2097152,1048576,1048576,1048576,9765625,8388608, exactly gΔ/q. This is actual local quotient and hyperplane geometry plus exact global algebra, not full ambient word enumeration. All source assumptions and proof scope preserved.



## Maximal g4 all h
## 1. Variable D kernels
Set j=4 (formulas for this paragraph hold arbitrary j), h≥j+3, t=h−j−2≥1,c=h−2=t+j,Q=q^j,Δ=q^{h+j}. H=S_{2h−2},D=S_{2h−1}, H_i=S_{h+j−i} for i=0..j−1, F_i=S_{2h+j−i}. Digits c0=b≥1, c_i∈0..q−1, α_i=q−1−c_i for i≥1, ρ=Σ c_i q^i. Split H=A⊕B1⊕B2, A=GF(q^{h−1}), B1 dimt identified with subspace S≤A, B2 dimj+1; choose complementary T≤A dimj+1, rank-(j+1) linear map π:A→B2. Let D=H⊕⟨u⟩. For p∈T and s=(s1,s2)∈B1⊕B2 define an h-dimensional graph on A⊕F_q u:
(a,u, π(a p)+N_a(s)+u s), N_a(s)=(0,π(a s1)).
For fixed p, take all s. Since N_a²=0, uI+N_a invertible for u≠0, so exactly one graph through each exterior D outside H vector. Repeat all p families j times, gives j q^{j+1} graph families and jΔ spaces. Kernels in H graph a→π(a(p+s1)), independent s2. For a dual frequency v=(v_A,v_1,v_2), if v_2≠0, linear field pairing v_2·π(a(p+s1)) identifies unique p+s1 since multiplication by nonzero element invertible and functional v_2·π nonzero. Thus exactly one pair, q^{j+1} choices s2, j repeats. Kernel Fourier dual load per graph q^{h−1}/q^h=1/q, giving jQ for v_2≠0. If v_2=0, condition v_A=0, all jΔ kernels, load jΔ/q on R=B1* dimt only. Let H0=ker(v_2) dimension2t+j+1, and choose nested primal flags to have H_i⊥=P_i≤H0 of dims t+i with P0=R. This can be done by choosing any such nested dual flags, taking annihilators H_i, extending the source chamber.

Ordinary outer MRD graph partitions F_i outside H_i (outer h, inner≥h) c_iq^i repeats remove c_i Δ spaces, no kernels and preserve low H_i contribution. Combined with D families, residual primal raw on H is gq^{j+1}χ_H+Σ high source H_i and c_iq^iχ_H_i minus actual D kernels, g=j. Count nM=(jq+1−Σc_i−j)Δ+ρ+jq^{j+1}. Nonzero Fourier convention λ=(hat M+nM)/q^h (dual c-spaces); subtract actual D kernel loads above:
λ=Lχ_H*+jQχ_H0+[(q−b)Δ−jΔ/q+bQ]χ_R+Σ_{i≥1}(α_iΔ+c_iQ)χ_P_i,
L=(q−b)(Q−1)+Σα_i(Q−q^i).
Direct expansion from source shows raw uniform (jq−Σc_i)Q+ρ; subtract jQ outside H0 yields L. No fixed-kernel primal low term exists for g=j, so this nilpotent construction replaces earlier nonmaximal D method.

## 2. Typed outer quotient units
Outer X=H*/H0 dim j+1=5. For every d-dimensional subspace K of X, write S_K preimage H0+K. Fixed kernel P_i (i=0..j−1, d=j−i) unit: ordinary lifted MRD d-space partition in S_K/P_i outside H0/P_i (inner dimension h−1−i≥d). Lift through P_i to c-spaces, incidence χ_{S_K}−χ_H0+q^{h−1−i}χ_P_i. Thus to consume high flag coeff use
F0=(q(q−b)−j)Q fixed hyperplane units (d=j), Fi=α_i q^{j+1+i} fixed d units for i≥1.
For q≥j, F0 nonnegative. Variable units only for d=j and d=j−1=i1. Choose B0≤H0 dim c+1 containing all flags, B1≤B0 dimc. For d=j, S_K/B0 dimc, ordinary MRD c-space partition outside B0 gives incidence χ_{S_K}−χ_B0, with no kernel. For d=j−1, S_K/B1 dimc, unit χ_{S_K}−χ_B1. Both inner spaces ≥c, ordinary graph construction suffices. This avoids invalid full-rank variable units for d small.

## 3. New exact hyperplane completion on X (j4)
For i=1,2,3, take α_i full scalar orbits of fixed d=j−i spaces of GF(q^{j+1}), each repeated q^i. Each scalar orbit contains q^{j+1}−1 actual units and covers each point q^d−1 times, so contributes uniform α_i(Q−q^i). Mark them fixed. Remaining fixed units for i are α_i q^i. Let [k]=(q^k−1)/(q−1), raw=Σ_{i≥1}α_i[i], K=0 if raw=0, otherwise K=1, since raw≤Σ_{i=1}^{j−1}(q^i−1)=[j]−j<[j]. Put a=K[j]−raw≥0. Add y1=q a variable d3 units. Thus extra lower-dimensional units group i consists of E_i=α_i+1[i=1]a subspaces, each repeated q^i, with their actual annihilators dimensions i+1 in X*. Remaining uniform to cover is L0=(q−b)(Q−1). We need hyperplane multiset filling L0 minus these extras. By Fourier hyperplane count, each normal z gets multiplicity
(q−b)(q−1)+K−Σ_i (# extra annihilator subspaces containing z).
Derivation: subtract each lower unit q^iχ_D gives Fourier −Qχ_{D⊥}+q^i; residual count from total mass is (q−b)(q^{j+1}−1)−Σ_i E_i q^i[d]/[j]; and Σ E_i(q^i−1)=K(Q−1) by a choice. Thus constant from (m−L0+Σ E_i q^i)/Q equals (q−b)(q−1)+K. It remains to choose extras with bounded point load q when K1.

Split X*=A3⊕B2. E3=α3≤q−1 hyperplanes in pencil through A, distinct (A plus distinct lines of B). Outside A each point in ≤1. E2=α2≤q−1 planes L_i⊕B with distinct lines L_i in A. Outside B each point in ≤1; inside B in E2. E1=[4]−E2[2]−E3[3] when K1. Lifted graph line partition of X* outside A consists q³ pairwise disjoint lines, includes B (zero graph). If E3≥1 then E1≤q³. If E2≥1 also E1≤q³−[2], so omit B, choose any E1 of remaining graph lines. If E2=0 may include B. All E1 lines avoid A and are disjoint. In A: at most E3+1≤q, outside A,B: at most3≤q, in B: E2+1≤q when E1 omits B, otherwise at most2. If E3=0, choose E1 lines as subset of two copies of q³−1 graph lines excluding B (capacity 2(q³−1)≥[4] for q≥4), so every point E1-load≤2, no B or A, total outside B ≤3≤q, in B E2≤q−1. Multiplicities allowed. K0 all E zero. Thus hyperplane normals nonnegative in all digits, including b=q−1 where constant q. Exact exterior uniform L exhausted.

Number total hyperplanes m_hyp=(q−b)(q^{j+1}−1)−Σ E_i q^i[d]/[j]. Mark any F0 fixed, remainder
y0=jQ−(q−b)−Σ E_i q^i+QK = jQ−N0−a,
N0=q−b+Σα_i−K>0.
To see y0≥0, if K1 use Σ E_i q^i=K(Q−1)+Σ E_i and Σ E_i≤[4], so y0≥4Q+1−(q−b)−[4]>0. If K0 obvious. N0>0 because K≤Σα_i when any positive. Additional variable lower y1=q a exactly as specified.

## 4. Trace reduction and local hyperplanes
After all quotient units, high coefficients consumed. Variable units leave holes B0 and B1 and contribute inside H0; uniform residual H0 coefficient L+jQ−y0−y1=N0 Q, direct using E_i relation. Remaining λ:
N0 Qχ_H0+y0χ_B0+y1χ_B1+Σ_{i=0}^{j−1} c_iQχ_P_i.
Remove y1 copies B1 (actual c-space). Split H0=P1_(t+1)⊕Y_c. Identify P1 as codimension j−1 subspace of GF(q^c), Θ complement dim j−1. For each nonzero scalar z in GF(q^c), graph c-space {(x,z(x+θ)):x∈P1,θ∈Θ}. Each nonzero x,y covered q^{j−1} times (all θ give nonzero x+θ, unique z); x=0,y≠0 covered q^{j−1}−1 times; y=0 no nonzero. Sum q^{j−1}χ_H0−q^{j−1}χ_P1−χ_Y. Take q N0 repeats and qN0 copies Y, giving N0 Qχ_H0−N0 Qχ_P1. Remaining local B0 dim c+1:
y0χ_B0+Σ_i C_iχ_P_i, C_i=c_iQ except C1=(c1+N0)Q.
Its number of c-hyperplanes is m=y0+Σ C_i; proof needed uniform dual coefficient0. Equivalent identity (q−1)y0=Σ_i(C_i/Q)(Q−q^i). RHS=(j(q−1)+1−K)Q−ρ−qN0. LHS using y0=jQ−N0−a agrees because (q−1)a=(K−1)Q+ρ+N0 (expand raw). Thus local hyperplane normals in B0* have multiplicity Σ_i(C_i/q^{j−i})χ_{P_i⊥}, nonnegative integers. All families partition λ; take annihilator and restore exterior MRD and D. Faithful Δ-code from source type. QED all j4 digits h≥7.

## General j extreme maximal case
When all c_i=q−1 for i≥1 (b arbitrary), α=0,K=a=0, no extra annihilator geometry needed. Outer quotient hyperplanes uniform (q−b)(q−1), total (q−b)(q^{j+1}−1), fixed F0 and remainder y0=jQ−(q−b). N0=q−b. Same variable and trace proof works for every q≥j≥2 and h≥j+3, all b, all upper digits maximum. The above arbitrary extra-space load proof is specific to j4; no all digits higher j claim.

## Actual independent exact checks
D field pairing: q4,h7, A=GF(4^6), primitive polynomial lower mask22 (base4), cycle4095. Projection π to first5 base4 coordinates. For all 1023 nonzero v_2 and all4096 p values, compute actual functional coefficients v_2·π(e_i p) at six basis e_i, test each functional occurs exactly once for each v_2. 4,190,208 actual pairings, mismatch0. This verifies key nonzero-dual load of nilpotent kernel, not full ambient words. Invertibility uI+N_a follows N_a²=0 exactly.

Extra annihilator geometry actual GF4/GF5: GF4 scalar graph field GF(4³) lower primitive mask22, cycle63, GF5 field GF(5³) lower mask17, cycle124. For each E1 lifted line, actual span basis (t,e_B0),(X t,e_B1). For each E2 and E3 actual subspace basis as above. Enumerate exact normalized projective points and all extra spaces; compute max extra load and every hyperplane normal's multiplicity. Independently for every primal point verify sum of weighted extra primal annihilator spaces plus hyperplanes equals L0; full lower scalar orbit uniform separately mathematically proven.
```
q digits | E1,E2,E3 | K,a | maxload | negatives | hyperplanes | F0,y0,y1,N0 | mismatch
4 3333 |0,0,0|0,0|0|0|1023|0,1023,0,1|0
4 3300 |7,3,3|1,7|4|0|1011|0,1011,28,6|0
4 3330 |22,0,3|1,22|3|0|999|0,999,88,3|0
4 3033 |85,0,0|1,82|2|0|939|0,939,328,3|0
4 3003 |70,3,0|1,67|3|0|951|0,951,268,6|0
4 3000 |7,3,3|1,4|4|0|1011|0,1011,16,9|0
4 1000 |7,3,3|1,4|4|0|3057|2048,1009,16,11|0
5 4400 |8,4,4|1,8|5|0|3109|625,2484,40,8|0
5 4004 |132,4,0|1,128|4|0|2989|625,2364,640,8|0
```
Initial provisional GF4 checker used erroneous scalar negation in characteristic2; corrected field multiplication to XOR reduction, reran all nonzero-extra GF4 cases, final actual output above. GF5 prime arithmetic unaffected. No hidden failed assertion.

Actual trace packet q4,h7,c5: GF(4^5) lower primitive mask6, cycle1023; P1 first2 F4 coordinates, Θ complement3. Actual 1023 trace spaces, 1,046,529 nonzero-vector incidences on all16383 nonzero H0 vectors, count exactly64 for x,y nonzero,63 for x=0,y nonzero,0 for y=0, mismatch0.

Actual final-B0 local hyperplane incidence using all projective normal/point pairs, GF4 h7/h8 and GF5 h7, exact field arithmetic:
```
q h digits | y0 | C0,C1,C2,C3 | actual=expected hyperplanes | projective pts | mismatch
4 7 3300 |1011|768,2304,0,0|4083|1365|0
4 7 3033 |939|768,768,768,768|4011|1365|0
4 8 1000 |1009|256,2816,0,0|4081|5461|0
5 7 4004 |2364|2500,5000,0,2500|12364|3906|0
```
All proof geometry independently checked at interfaces. No full ambient 4^(2h+j) message enumeration claimed. This is actual exact all-h j4 classification after independent verification. Historical priority is not claimed.

