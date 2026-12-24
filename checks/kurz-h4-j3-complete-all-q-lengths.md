# Complete h=4,j=3 divisible additive code length classification, all prime powers q≥3

An independent audit audited the parameter arithmetic, canonical Apéry argument, strict generating-set irreducibility, and geometric constructions for this exact scope. The three constituent proofs below are organized as I: full analytic classification, II: old generators and new A/B construction, III: new C core partition. Earlier broader existence-only remarks and intermediate numerical checkpoints are historical evidence; the headline theorem is the all-q h4,j3 classification only, not every h=j+1 or q2. Primary Kurz https://arxiv.org/html/2611.41770v2 Theorem 5.17 restricts h≥j+2 and Remark E.2 excludes h4,j3 from its stated j3 minimal semigroup. Source Lemmas 5.5, 5.16, 5.20 and standard MRD/spreads/Singer credited; source Proposition B.5 includes lower j2,h4. Targeted exact title/parameter search found the original and related results, no matching all-q h4,j3 theorem. Historical priority not certified.

Independent checks (not the author checks below): canonical expansion by repeated quotient on every nondivisible residue for q3 and4, deterministic spread of residues q5,7,8: respectively 1458,12288,9601,10287,10499 = 44,133 checks. Verify minimal quotient before and at canonical sign. Independently verify exact old T3 cone and overlay remainder inequality across all b,x,a,g for q3/4/5/7/8/11/13: 16,584 case controls. New B-family exact target shift and C-family core uniform identities: 1,348 controls across q3/4/5/7/8/11/13/17. Symbolic review: q-carry low digits identity, high tail criterion, no residue carry below Δq⁴; newly retained top generator digit b>f; lower-layer q-divisible exception contradiction from 1+1≠0 modq≥3; positive leading carry impossible for new types. C core partition distinct hyperplanes in quotient, each p-line meets both outside hyperplanes only at p, MRD partitions remaining outside their intersection, and lifted family exact incidence at common P1. For B and old T3, all restoration coefficients and local uniform nonnegative, divisibility of flag coefficient by local power explicit. This closes construction as well as semigroup necessity. No historical firstness claim. Scope excludes q2 and arbitrary h=j+1 beyond h4.

# Complete analytic h4,j3 length semigroup for every prime power q≥3

Primary Kurz arXiv:2611.41770v2 Section5.3 necessary conditions N1 point cardinality via canonical S_q(r)-adic leading, N2 strict residue counting; Lemma5.16 q-scaled semigroup; Theorem5.17 Eq4/Cor5.18 require h≥j+2 and do NOT cover h4,j3. This packet proves exact all-q analytic semigroup/minimum generator list for h=4,j=3,q≥3, using previously constructed all old T_j types and three genuinely new irreducible families (Part II of this record, Part III of this record). No finite q extrapolation. Earlier q3/4/5 exact censuses agree but NOT used for proof. No h other than4 or q2 classification claim here. Earlier checkpoint only; final scope as above.

Let H=q⁴, Q=q³, Δ=q⁷. gsp=Δ+Q, gpg=q⁸+H+1. Define old extrapolated G (only a convenient set of actual constructed lengths, not assumed necessary complete):
G(i,u,f)=((3−i)q+1)Δ+q^i u+f H, i0,1,2,1≤u<q^{3−i},q∤u,0≤f≤3−i.
Three basics Δ,gsp,gpg. New lengths:
A(a)=(q+1)Δ+H+a q²+1, 1≤a≤q−1.
B(a,x)=(2q+1)Δ+H+xq+a q²+1,1≤x≤q−1,0≤a≤q−1.
C(a,x,b)=(2q+1)Δ+2H+xq+a q²+b, b1 or2,1≤x≤q−1,0≤a≤q−1.
All above have actual faithful Δ-divisible codes by frozen h=j+1 types/new geometry and lower j≤2 source regime; new A/B/C each irreducible by no-carry canonical proof (q≥3). We prove their union generates N1/N2, then identify exact irreducibles.

## 1. Exact Apéry inequality (general identity; used h4,j3)
For arbitrary h,l=h+j, Δ=q^l, residual 0<ρ<Δ, κ=ceil(ρ(q^h−1)/Δ) (noninteger quotient by gcd, equals strict N2 minimum). N1 asks canonical leading coefficient of point count [h]n nonnegative in S_q(r,0), r=l+h−1, s_i=q^i[r+1−i]. For n=ρ+(κ+v)Δ, v≥0, low l coefficients are base-q digits of M=(1−q^h)ρ mod Δ, since (q−1)s_i=q^{l+h}−q^i. Write σ digit sum of M. Strip low l coefficients and divide by Δ; remaining point integer x has (q−1)x=(κ+v−σ)q^h−v. Its first h−1 canonical digits therefore base-q digits of v mod q^{h−1}. Put v0=v mod q^{h−1}, σ0=digit sum(v0), V=floor(v/q^{h−1}); final leading coefficient sign given by
q(κ+v−σ−σ0)≥V.
This is exact N1/N2 test. For v<q^{h−1}, reduces v−s_q(v)≥σ−κ. No use of Thm5.17 outside stated scope.

## 2. All nondivisible residues h4
Write ρ=F H+d Q+u with 0≤F<Q,0≤d<q,1≤u<Q,q∤u; write u=b+xq+a q², b∈1..q−1, x,a∈0..q−1. Put ε=1[F<u]. From expression for κ, κ=Fq+d+ε (since F<u iff ρ<u q⁴). Modular low digits are M=(F−u+ε Q)H+dQ+u, so σ=s_q(F−u+εQ)+d+s_q(u).

If F≥u, ε0 and s_q(F−u)+s_q(u)≤F, hence σ−κ≤0; no penalty.
If F<u, add u+(F−u+Q)=Q+F in base q across3 digits. Let c be number of carries (1..3), then s_q(u)+s_q(F−u+Q)=1+s_q(F)+(q−1)c. Thus σ−κ=s_q(F)+(q−1)c−Fq≤(q−1)(c−F); if F≥3, no penalty. For F∈{0,1,2} (<q), equality; carry count c=3 if b>F, else2 if x>0, else1 (when F<u and b≤F,x0,a>0). Reason low digit subtract F−b: if b>F borrow through all remaining digits, otherwise no low borrow, next borrow iff x>0, otherwise high borrow. F0 c3 always.

Thus deficit (σ−κ)/(q−1) positive only 1,2,3. For δ∈{1,2,3}, minimum v≥0 with exact N1 tail sign is v=qδ: for v<qδ≤q², write v=qz+w with z<δ≤3≤q, then v−s(v)=(q−1)z<(q−1)δ. At v=qδ, if δ<q equality; if δ=q=3, v=q² has digit sum1, v−s(v)=q²−1≥q(q−1). All v≤q²<q³ so tail simplification valid. Therefore exact nondivisible Apéry minimum m(ρ)=ρ+(κ+q max(0,c−F))Δ when F<u,F≤2, and m=ρ+κΔ otherwise. This formula is derived here, not extrapolated Eq4.

## 3. Exhaustive decomposition of Apéry minima
In every case below add d*gsp to the listed length; this adds dΔ+dQ exactly. Cases disjoint:
- F≥u: m without d*gsp = u*gpg+(F−u)q*gsp.
- F≥3 and F<u: G(0,u,3)+(F−3)q*gsp.
- F0: G(0,u,0).
- F1 and F<u,b>1: G(0,u,1).
- F1,b1,x>0: B(a,x).
- F1,b1,x0,a>0: A(a). Case u1 was F≥u.
- F2 and F<u,b>2: G(0,u,2).
- F2,b1 or2,x>0: C(a,x,b).
- F2,b2,x0,a>0: A(a)+gpg.
- F2,b1,x0,a>0: G(2,a,1)+gpg. Case u≤2 handled F≥u.
Each equality direct substitution of exact κ and penalty above. For any ρ divisible q, use source Lemma5.16 (valid independently of Eq4) A^4(l)∩qZ=q A^4(l−1). Lower l6 corresponds j2,h4, strict source Cor5.18 range q≥3 and already completely constructed. Its scaled G are the lower i≥1 G above, scaled gpg decomposes into q identical gpg, scaled other basics are Δ,gsp. Residue0 multiples Δ. All n satisfying N1/N2 equal m(ρ)+kΔ (minimal by exact criterion; closure under adding Δ via code or N1 generator and N2). Therefore all necessary n generated by G+A+B+C+basics. Every generator is actual by prior geometry. Conversely every actual code satisfies N1/N2. Exact equality of length semigroup established all prime powers q≥3.

## 4. Exact minimum generators
New A,B,C each irreducible by frozen canonical-leading0 no-carry proofs. Three basics irreducible: Δ least positive, gsp<2Δ, and gpg has n−ρ q^h=1 for ρ=H+1; any decomposition would either carry residues (N2 implies sum>Δ H>gpg), or no carry and N2 gap≥2. For all other G, residue ρx<Δ and x≤(3q+1)Δ+3H+Q<Δ H since q≥3. Thus any two-positive decomposition x=y+z has no residue carry (else N2 sum>Δ H); k_y,k_z≥1.

Top G(0,u,f) (f0..3), b=u modq: irreducible iff b>f.
Proof b>f: at least one nondiv residue in decomposition. If such summand has initial b_y>F_y (where F_y=floor(ρ_y/H)≤f≤3), then new Apéry gives k_y≥3q+1 (if F_y≤2, carries3, if F_y=3 then F_y<u_y because b_y≥4 and κ≥3q+1); impossible since target k=3q+1 and k_z≥1. If other summand divisible q, b_y=b>f≥F_y, impossible. If both nondiv, both initial digits≤their F, so b_y+b_z≤F_y+F_z≤f; their modq sum cannot equal b>f. Thus irreducible.
If b≤f and f1 or2, exact Apéry penalty smaller than old G, so G decomposes as shorter minimum plus positive Δ repeats. If f3 and u≤3, exact κ=3q+0, shorter. If f3 and u>3,b≤3, explicit decomposition:
  b1,x>0: gpg+G(1,x+a q,2);
  b1,x0,a>0: gpg+G(2,a,1)+q*gsp;
  b2,x>0: gpg+C(a,x,1);
  b2,x0,a>0: 2*gpg+G(2,a,1);
  b3,x>0: gpg+C(a,x,2);
  b3,x0,a>0: 2*gpg+A(a).
All have exactly k=3q+1 and same residue. Thus all other top G redundant.

Lower G(i,u,f), i≥1 irreducible: if both summands divisible q, divide by q and use source strict lower j2 irreducibility (iterating if needed). If at least one nondiv, sum residue divisible q forces both nondiv. F_y+F_z≤f≤2. F0 nondiv summand has k≥3q+1, exceeds target k≤2q+1. Thus both F_y=F_z=1, only possible f2,i1. To keep ksum≤2q+1, both initial digits must equal1 (else F1,b>1 gives k≥3q+1), then sum initial digits2 not divisible by q≥3. Contradiction.

No duplicates among retained types: basic distinct, lower vs top nondiv by residue, A/B/C nondiv and lower k respectively q+1,2q+1 vs top3q+1, A and B separated by x0 vs x>0, C by F2. Hence exact minimum generating set: three basics, all lower G i1,2, top G i0 with b>f, ALL A/B/C. Count
3+(q−1)(2+3q)+(q−1)(3q+1)+q² Σ_{f=0}^3 max(q−1−f,0).
For q3 gives72; for q≥4 simplifies 4q³−4q²−3q (q4 180,q5 385). This is complete all prime powers q≥3 analytic classification.

## Independent symbolic-branch finite controls
Not a q sweep: selected F∈{0,1,2,3,4, floor(q³/2),q³−1}, b∈{1,2,min(3,q−1),q−1}, x,a∈{0,1,q−1}, d∈{0,q−1}, deduplicate. Compute analytic case formula and exact decomposition above; independently check canonical N1 via recurrence on all resulting actual m and check preceding k−1 fails N1 whenever penalty>0 (otherwise preceding violates N2). BigInt arithmetic throughout. Results q3:252 distinct residues,9 branches (no F2high possible); q4:378; q5,q7,q8,q11,q17 each504, all10 branches. Every N1 minimum mismatch0, decomposition mismatch0. Previous exact full q3/4/5 censuses agree counts, not used for proof. No q6+ semigroup sweep.

All actual geometry of new generators verified and frozen in previous two h4 notes; lower source layers and all old T_j types actual independently established. No arbitrary h=j+1 classification; general tail formula available for future. No public/remote write.


---

# New h=j+1 regime: all old T_j types realizable, plus new irreducible base lengths

Primary Kurz arXiv:2611.41770v2 Lemma5.20 source T_j (type and length), Theorem5.17 Eq4 strictly requires h≥j+2 (except j1,h2), Cor5.18 under same/stronger conditions. Previous all-j theorem intentionally did not claim h=j+1. This packet proves (I) all T_j lengths still actual for h=j+1, ANY q,j (including j>q, existence only); (II) a new infinite irreducible generator family for ALL h≥3,j=h−1; (III) a second new family h4,j3 for all q. No full h=j+1 classification, no extrapolated Eq4. Source prior h3 cases credited: Proposition E.4(b) q2,h3 length107, Eq12 q3,h3 lengths1003,1006, Remark E.3 q4,h3 contains analogous family. Primary PDF find 8839 and82193 no hits; search exact new lengths and current AI archives returned source/mirrors only. New proof scope h≥4 and uniform construction, not firstness claim for h3. Earlier checkpoint only; final scope as above.

## I. All source T_j types exist when h=j+1 (existence only)
Let Q=q^j, Δ=q^{2j+1}, h=j+1, any j≥1, q prime power, g∈0..j, r=j−g, s=rq−j, digits c0=b≥1,c_i∈0..q−1, α_i=q−1−c_i for i≥1, C=Σc_i,ρ=Σ c_iq^i. Source chamber F_i=S_{2h+j−i}, H_i=S_{h+j−i}, A0=S_{h−1}. H=H_0=D=S_{2j+1} since h=j+1. Source first low coefficient (q−b)q^h and gq^{j+1}D coincide. Remove c_iq^i ordinary h-space MRD partitions F_i outside H_i. Residual M in H:
((q−b+g)q^h+b)χ_H+Σ_i(α_iq^{h+i}+c_iq^i)χ_H_i+r q^{h+j+1}χ_A0.
Desired residual count (jq+1−C)Δ+ρ+gq^{j+1}. Fourier dual j-space target in H*dim2j+1:
λ=Lχ_H*+Σ_i(α_iΔ+c_iQ)χ_P_i+Uχ_W,
L=(gq−C)Q+ρ,U=r q^{2j+1}, P_i=H_i⊥ dim i,W=A0⊥ dim j+1.
No D exterior needed, and no low common R saturation.

As prior cone substitution, replace t_i ordinary packets by cones through A0 (count q^{j+1−i}[h]_q, exterior unchanged, extra kernel point load same count). R=Σ t_i q^{j−i}; dual L increases R, U decreases R[h]. If C>gq choose z_i≤c_i totaling C−gq, t_i=q^i z_i, R=(C−gq)Q. Else R=0. Thus L+R≥0. When R>0, R≤sQ since C≤j(q−1), and U−sQ[h]_q=Q(g q^{j+1}+s)/(q−1)≥0. So no overconsumption.

Typed Singer×MRD overlay through P_i, d=j−i, inner W/P_i dim d+1, outer complement dim j. Each packet covers outside W with η_i=q^d−1 and P_i incidence q^{d+1}(Q−1). α_i q^i repeats consume high α_i(Δ−q^{j+1}). Full unmodified overlays leave uniform outside W T0=(q−b)(Q−1)−sQ. With cones R and removing k_i packets δ=Σ k_i η_i, residual T=T0+R+δ. If negative, remove one packet at a time until T≥0. Possible because removing all leaves L+R≥0. Overshoot δ<−T0−R+q^{j−1} (when any reductions needed). Now crucial dimension: H*/W dim j EXACT. Cover remaining T exterior by T repeats ordinary j-space MRD partition H* outside W. Residual in Wdim j+1:
Aχ_W+Σ C_i'χ_P_i,
A=U+L−R([h]−1), C_i'=c_iQ+α_i q^{j+1}+k_i q^{d+1}(Q−1).
Each C_i'/q^d integer. Local uniform dual hyperplane coefficient u=(m−A−ΣC_i')/Q, where m point mass/[j], direct prior identity yields
u=q+(r q^{j+1}+q−b)(q−1)−q(R+δ).
At R=δ0, follows A minus earlier maximal local coefficient = (r q^{j+1}+q−b)(Q−1). Each cone shift decreases A by R([h]−1)=Rq[j] hence u decreases qR; each removed overlay increases flag coeff, decreases u by q δ. If reductions needed, R+δ<−T0+q^{j−1}, so u> b+qQ(g+q−b)−Q>0. If none and R>0, R≤sQ gives u≥q+(q−b)(q−1)+g qQ>0, if R0 obvious. Thus actual local hyperplanes via nonnegative integer normal multiplicities u and C_i'/q^d on annihilator flags. Annihilate and restore exterior graphs/cones. Source type faithfully Δ-divisible by Lemmas5.3,4.2. This proves existence only, NOT equality of lengths to old generator semigroup (below new lengths actually lie outside it).

## II. New irreducible infinite family
For every h≥3,q prime power,j=h−1,1≤a≤q−1,
n=(q+1)q^{2h−1}+q^h+a q^{h−2}+1
is an actual faithful Δ=q^{2h−1}-divisible length and irreducible already in N1/N2 semigroup. This is beyond the source generator formula extrapolation.
Point type in V dim3h−1, nested Wdim h+1⊂Bdim2h−1⊂Fdim2h+1⊂V:
χ_V+a q^{h−2}χ_F+(q−a) q^{2h−2}χ_W.
Point count [h]n by expansion of brackets, coefficients divisible by q^{r+1−dim} with r=3h−2, so q^r-divisible via Lemma5.3. Remove ordinary h-space MRD V outside B and a q^{h−2} repeats F outside W. Residual in B is χ_B+[(q−a)q^{2h−2}+a q^{h−2}]χ_W, desired h-space count (q−a)Δ+q^h+a q^{h−2}+1. Dual c=h−1 spaces in B*dim2h−1:
λ=Lχ_B*+[(q−a)Δ+a q^{h−1}]χ_P, P=W⊥ dimh−2, L=(q−a)q^{h−2}(q−1)+1.
Full c-cone family through P has incidence χ_B*+q[h]_qχ_P. Take (q−a)q^{h−2}(q−1) repeats, leaves χ_B*+q^hχ_P. Choose hyperplane B' dim2h−2 containing P, partition by c-spread. Outside B' all c-cones through P (one per quotient point outside B'/P) have count q^h and incidence χ_B*−χ_B'+q^h χ_P. Combined exactly residual. Annihilate and restore exterior. Faithful code exists.

N2 lower sharp: residue ρ=q^h+a q^{h−2}+1 for h≥3, ρ<Δ. κ=floor(ρ(q^h−1)/Δ)+1=q+1 (a/q correction strictly between0 and1 after small terms). For j=h−1≥2 this residue produces extrapolated Eq4 overestimate for h≥? v=0, floor ρ/q^{j+1}=1 (since q^{j+1}=q^h), penalty q(j−1)>0. Actual length proves formula must not be extended outside source range.

Irreducibility: point cardinality [h]n canonical S_q(r,0) expansion digits1,a,q−a at indices0,h−2,2h−2 (<r=3h−2), leading0. For s_i=q^i[r+1−i], carry identity q s_i=s_{i+1}+q s_r. If [h]n=sum of point cardinalities of two positive lengths satisfying N1 (nonnegative canonical leading), normalizing their sum can have no carries, because each adds positive leading and target has leading0. Thus both leading0 and split actual digits. One summand lacks unique V digit. Its point cardinality x q^{h−2}[2h+1]+y q^{2h−2}[h+1], 0≤x≤a,0≤y≤q−a. Mod [h] both brackets ≡1 and q^{2h−2}≡q^{h−2} (q^h≡1). Hence [h] divides x+y, but x+y≤q<[h], so zero. No positive split. Genuine minimum generator of actual code length semigroup because any code length satisfies N1. h3 known q2/q3/q4 cases credited, h≥4 infinite extension.

## III. Second irreducible family h4,j3 all q
For every b1..q−1,a0..q−1:
n=(2q+1)q⁷+q⁴+bq+aq²+1.
Canonical type χ_{S11}+bqχ_{S10}+aq²χ_{S9}+(q−b)q⁵χ_{S6}+(q−1−a)q⁶χ_{S5}+q⁸χ_{S3}. Point mass [4]n and correct divisibility by coefficient dimension check. Central H=S7, W=S3⊥dim4, P1=S6⊥dim1,P2=S5⊥dim2. Use ordinary outer MRD and cone replacements through S3 exactly as Part I, set Q=q³, α1=q−b, α2=q−1−a. Residual dual uniform L=(q−a−b)Q−α1 q−α2 q²+1, W coeff U=q⁷, high flags α_iΔ+c_iQ. Full overlays leave T0=−(q−1)Q+1, desired total R+δ=N=(q−1)Q−1. Local normal uniform initially u0=q N+1, decreases q(R+δ) as prior identity (h4). Need exact T=0, then u=1.

If a≤q−2, choose z_i≤(1,b,a) chunks totaling min(1+a+b,q−2), t_i=q^i z_i, R=min(1+a+b,q−2)Q. L+R≥0: if all chunks taken, obvious; otherwise a+b≤2q−3 so L+R≥Q−α1 q−α2 q²+1>0. Take δ=N−R, achievable through reducing overlays (nonlast packet increment q²−1, last individual exterior unit1 with capacity α2 q²(q−1)≥q²−1). Full capacity B gives L+R≥0 iff δ≤B. Interval argument exact. If a=q−1, remove one i1 overlay δ=q²−1, take R=N−δ=(q−1)Q−q² via q−2 chunks from c2 (t2=(q−2)q²) and q−1 actual c1 cone replacements (t1=q−1≤bq). Both valid. R≤N ensures U−R[4]>0 since N[4]<q⁷. Thus local A,C from general overlay and cone shift, uniform1, flags integral, exact hyperplane decomposition.

Irreducibility as above leading0 means no canonical carries, unique V digit1 absent in one positive summand. Its point mass mod[4] = X(q+q²)+Y q²+z[3], where X sum of digits at indices1,5 (≤q), Y at indices2,6 (≤q−1), z∈{0,1} digit8. If z0, divisible q and <q[4], so any multiple[4] must zero. If z1, congruent1 modq and <(q+1)[4], so must equal [4]. Subtract [3], divide q gives X+(X+Y)q=q². Modq X=0 orq; X0 forces Y=q impossible, X=q forces Y=−1 impossible. Thus no split, genuine new minimum generator.

## Exact controls and remaining scope
Actual GF3/GF4 first family h4, dual dim7 all nonzero vector points, weighted actual 3-cones, 3-spread of B' dim6 (field GF(q³) primitive lower masks7,22) and exterior cones through P. All ranks checked by span cardinality, all targets independent incidence:
q3 a1 n8839 dual4465; a2 n8848 dual2287. q4 a1 n82193 dual49425, a2 n82209 dual33057, a3 n82225 dual16689. All expected counts equal, rankBad0,mismatch0.

Actual second family dual dim7: d2 overlay scalar graph over GF(q³), d1 unit exterior points quotient, Wdim4 actual weighted hyperplanes. All actual nonzero vector target loads, rank checks. Raw:
```
q a b | R | removed d2 packets,last units | A C1 C2 | actual=expected count | n
3 0 1|27|3,2|1165,2295,396|9967|15394
3 2 2|45|1,0|403,837,54|2725|15415
4 0 1|128|4,3|5765,16960,1776|104197|147717
4 2 3|128|4,3|5549,16576,1392|38701|147757
4 3 1|176|1,0|1589,4864,192|51061|147765
4 3 3|176|1,0|1469,4480,192|18301|147773
```
All rankBad0,mismatch0. Generic Part I local actual W4 all vector loads for eight cases q2,j3 (j>q),q3,j3,q4,j3 all mismatch0; examples q3 digits222,g1 R81,T26,u86,m3590; q4 digits333,g0 R576,T63,u7,m1087; q4 digits100,g1 δ135,T4,u1009,m135361; q2 digits111,g3 R0,T31,u3,m71.

Exact necessary semigroup census (independent canonical expansion recurrence at every residue, N2 minimum then k until N1, compare all positive residue pairs for irreducibility) yields q3,h4,j3 72 minimal generators,20 outside extrapolated G; q4,h4,j3 180 minimal generators,39 outside extrapolated G. Parts II and III construct respectively 2+6 of q3 novel,3+12 of q4 novel. Old G types all actual from Part I, lower source layers known. Remaining new family at ρ≈2q⁴, corresponding canonical digits B∈{1,2} at V11 with high H7 term (2−B)q⁴, bq F10, aq² F9, (q−b)q⁵H6, (q−1−a)q⁶H5, no A0. Its simple ordinary outer + full overlay + global exterior MRD local uniform =−B(q−1), negative, so current architecture cannot directly work (not code impossibility; other high flag partition possible). For q3 remaining12, q4 remaining24 novel lengths; no full classification. Need alternate partition next. Source h3 small cases computer known. No all h/j regime claim.


---

# Third h4,j3 new generator family: exact core partition and complete fixed q3/4/5 classifications

Primary Kurz arXiv:2611.41770v2 Lemmas5.3,4.2,5.20 type divisibility; Theorem5.17 and Cor5.18 exclude h=j+1 (except j1,h2). Prior Part II of this record established all old T_j types existence in h=j+1, first and second irreducible new families. This achieves the previously remaining third family by a different exact dual partition, not by assuming Eq4. For every prime power q≥2, h4,j3, Δ=q⁷, B∈{1,2},1≤b≤q−1,0≤a≤q−1, actual faithful length
n=(2q+1)q⁷+2q⁴+bq+aq²+B.
For q≥3 all are irreducible in N1/N2 and actual code semigroup; q2 B1 irreducible, B2 may be reducible (canonical digit B2 invalid). Combined with two new families and old source types, exact necessary-semigroup census proves COMPLETE length sets/minimum generators for q3,q4,q5,h4,j3, with 72/180/385 generators respectively. No all-q h4 classification claim based on finite census. Earlier checkpoint only; final scope as above.

## Source type, residual and exact reduction to core
Canonical point type nested V=S11,F1=S10,F2=S9,H=S7,H1=S6,H2=S5:
Bχ_V+bqχ_F1+aq²χ_F2+(2−B)q⁴χ_H+(q−b)q⁵χ_H1+(q−1−a)q⁶χ_H2.
All coefficients allowed for q≥2, nonnegative; point cardinality [4]n follows bracket expansion; coefficient dimensions imply q^10-divisibility by Lemma5.3. Remove B ordinary 4-space MRD partitions V outside H, bq repetitions F1 outside H1, aq² repetitions F2 outside H2. Residual M in Hdim7:
((2−B)q⁴+B)χ_H+[(q−b)q⁵+bq]χ_H1+[(q−1−a)q⁶+aq²]χ_H2.
Its required 4-space count nM=n−(B+b+a)q⁷. Fourier dual 3-space target in H*:
λ=Lχ_H*+[(q−b)q⁷+bq³]χ_P1+[(q−1−a)q⁷+aq³]χ_P2,
L=(2q+1−B−b−a)q³+B−(q−b)q−(q−1−a)q², P1=H1⊥dim1,P2=H2⊥dim2.

Take (q−1−a)q²(q−1) repeats of all 3-space cones through P2. Each complete cone family contributes χ_H*+q[4]_qχ_P2 (quotient dimension5). This consumes (q−1−a)(q⁷−q³) high flag and uniform (q−1−a)(q³−q²). Next choose a 2-spread of H*/P1 dim6 via GF(q²)^3; all preimages through P1 form a 3-space family incidence χ_H*+(q⁴+q²)χ_P1. Repeat (q−b)(q³−q) times, consumes (q−b)(q⁷−q³) high P1 and corresponding uniform. All nonnegative. Remaining:
[(2−B)q³+B]χ_H*+q⁴χ_P1+(q−1)q³χ_P2.
If B1, remove one Singer scalar family of 3spaces of GF(q⁷), uniform q³−1, reducing coefficient q³+1 to2. If B2 uniform already2. Thus common core
λ_core=2χ_H*+q⁴χ_P1+(q−1)q³χ_P2.
Earlier simple W4-local overlay failed due to negative local uniform −B(q−1); this reduction instead uses global nonnested exterior partitions.

## New exact core partition
Let V'=H*/P1, vector dim6, p=P2/P1 a point. Choose two DISTINCT hyperplanes S1,S2≤V' containing p, intersection R dim4. Choose arbitrary lines T_i≤S_i (may coincide) for i1,2. Lift S_i and T_i through P1 to respectively dim6 and dim3 in H*. In each lifted S_i, take ordinary lifted MRD partition outside lifted T_i into 3spaces, outer3,inner3; q³ spaces each, no P1 contained. Combined incidence χ_{lift S1}−χ_{lift T1}+χ_{lift S2}−χ_{lift T2}. Subtract these 2q³ spaces from λ_core. On nonzero quotient points of V', target for remaining 3spaces containing P1 becomes
ν=2χ_V'−χ_S1−χ_S2+χ_T1+χ_T2+(q−1)q³χ_p.
Every quotient line will lift to 3space through P1, duplications allowed.

Take all quotient lines through p not contained in either S1 or S2. Equivalently one for each projective point outside both hyperplanes S1/p,S2/p of V'/p dim5. Number [(q^5−1)−2(q^4−1)+(q³−1)]/(q−1)=(q−1)q³. Each line through p outside both has all other points outside both, covers each such point exactly once. Their incidence is χ_V'−χ_S1−χ_S2+χ_R+(q−1)q³χ_p. Subtract from ν, remaining χ_V'−χ_R+χ_T1+χ_T2. Ordinary line MRD partition V' outside R dim4 (outer2) gives q⁴ lines, and include two lines T1,T2. This partitions ν exactly. All lifted lines through P1 count (q−1)q³+q⁴+2, exactly λ_core(P1) (P2 includes P1). The earlier non-P1 MRD families do not contain P1. Thus every vector point inside/outside P1 covered prescribed times. QED exact core and residual λ, annihilator yields actual primal 4spaces; restore exterior MRD. Source Lemma4.2 gives faithful Δ-code.

## Genuine irreducibility q≥3 (also B1 q2)
Canonical Sq(10,0) digits B at index0, b at1, a at2, 2−B at4, q−b at5, q−1−a at6; leading0 when q≥3, or q2 B1 only. Carry identity q s_i=s_{i+1}+q s_r forces no carries in any decomposition of a leading0 canonical sum into nonnegative leading expansions. So any summands split exact digit counts. Mod [4], grouped expression of a summand is
Z[3]+X(q+q²)+Y q²,
where Z from indices0,4 (≤2), X indices1,5 (≤q), Y indices2,6 (≤q−1). Full expression exactly2[4]. Any positive proper digit split that is divisible by [4] must thus have expression [4] (all weights positive). Modq forces Z=1 (also q2), subtract [3] and divide q: X+(X+Y)q=q², so X=0 orq, first requires Y=q impossible, second Y=−1 impossible. Hence no split into N1-positive lengths; actual irreducible generator. For q2 B2 digit at index0 equals q, carry occurs, not claimed irreducible; exact census confirms only B1 third cases irreducible. Construction still actual B2.

## Exact independent actual core and whole third-family dual
For q3/q4 actual H7 coordinate basis, P1=first coord, P2=first2. Choose quotient S1,S2 distinct coordinate hyperplanes excluding last or penultimate, T1=T2 first quotient2 coords. MRD actual field GF(q³) primitive masks7 (q3),22(q4), GF(q⁴) masks5(q3),27(q4). Enumerate all actual 3space graph bases and every nonzero vector, rank by span size; compare all H7 target points.
q3 core: non-P1 phases54, p-cones54, line-MRD81, T1/T2=2, total191, rankBad0,mismatch0 on2186 vectors.
q4 core: phases128,192,256,2, total578, rankBad0,mismatch0 on16383 vectors.

Full dual third-family check includes actual P2 cones, P1 quotient 2-spread GF(q²)^3 (primitive masks5 for q3,6 for q4), actual core, and B1 Singer actual GF(q⁷) primitive masks16(q3),27(q4). All nonzero vectors compare λ; all rank/point mismatch0:
q3 B1,a0,b1 n15475, actual dual11101=expected.
q3 B2,a2,b2 n15497, actual2375=expected.
q4 B1,a0,b1 n147973, actual115205=expected.
q4 B2,a3,b3 n148030, actual16958=expected.
Actual geometry whole central H7, weighted repetitions allowed, not full original V11 messages.

## Fixed q3/q4/q5 complete h4,j3 classification via exact necessary census
Source N1=[h]n in L_{l+h−1}^q (canonical leading coefficient≥0), N2 strict n>ρ q^h when ρ=n modΔ positive. Compute every minimum m[ρ] by starting k=floor(ρ(q^h−1)/Δ)+1, increasing until canonical leading≥0. Canonical recurrence x←(x−(x modq)[r+1−i])/q, i0..r−1, leading x≥0; all calculations exact integers. Then each m[ρ] irreducible iff no positive residues a,b with a+b≡ρ and m[a]+m[b]≤m[ρ] (positive residue0 summand Δ would contradict minimal residue). Every length satisfying N1/N2 is m[ρ]+kΔ (semigroup closure and all positive Δ), so Δ plus irreducible minimums generate exactly. Independently compute old G formula (only candidate set, no Eq4 extrapolation), and three new parameter families A/B/C. Executed results:
q3 Δ2187: necessary min generators72; old G97 distinct; outside old G20 exactly A2+B6+C12, all irreducible. Union G+A+B+C contains all72, no missing.
q4 Δ16384: necessary180; G237; outside G39 exactly A3+B12+C24. All irreducible, no missing.
q5 Δ78125: necessary385; G471; outside G64 exactly A4+B20+C40. All irreducible, no missing.
All old G types actual by previous h=j+1 proof and lower j≤2 layers actual by source/previous all-j range, basic lengths known. Thus every actual necessary min generator constructed. Exact length sets and min bases = these finite censuses. This is complete q3/4/5,h4,j3, with all q third-family construction, NOT a proof all q h4 classification. q2,j3>q: exact necessary18, 9 outside old G; new A1+B2+C2(B1 only) cover5, remaining four641,643,645,647 outside these constructions. No q2 full claim.

## New general exact Apéry bridge (for follow-up, not guessed formula)
For any h,j with l=h+j, Δ=q^l, residue ρ>0, κ=ceil(ρ(q^h−1)/Δ) (strict N2 minimum since gcd(q^h−1,Δ)=1). Let low canonical digits be base-q digits of M=(1−q^h)ρ mod Δ, σ=sum digits. For n=ρ+(κ+u)Δ, u≥0, strip low l canonical point-S digits from [h]n. Since (q−1)s_i=q^{l+h}−q^i, the remaining scaled tail x satisfies (q−1)x=(κ+u−σ)q^h−u. Its first h−1 canonical digits are base-q digits of u mod q^{h−1}. Let u0=u mod q^{h−1}, U=floor(u/q^{h−1}), σ0=digit sum(u0). After stripping these, leading coeff nonnegative iff q(κ+u−σ−σ0)≥U. Thus exact N1/N2 Apéry minimum via single integer inequality; for u<q^{h−1}, reduces u−digit_sum(u)≥σ−κ. This formula is valid independent of source Eq4 limits, and may underpin further general h=j+1 necessary classification. No unproved conclusion here.

End of intermediate proof checkpoint.
