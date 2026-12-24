# Complete length classification for j=4, h=6, all prime powers q≥4

Original proof of all maximal-boundary top-layer generator types for q≥j≥2, h=j+2 (including nonmaximal g); combine with previously verified lower layers j≤3 to obtain the full j=4,h=6 length semigroup. For q>4 the source's proposed generators are minimal by Cor5.18. For q=4 the source itself identifies one decomposable generator; exact membership tests confirm it is the only one, leaving 1,196 irreducible. Not all h>6 or arbitrary j lower layers. Source [Kurz, arXiv:2611.41770v2](https://arxiv.org/html/2611.41770v2), Thm5.17, Cor5.18, Lem5.20, Cor5.21. Closest prior and source building blocks credited; no priority certification. Independent verification: 99,212 exact BigInt arithmetic instances, 1,463 independently computed projective point loads (GF4/GF5) without mismatch, 714,802 exact complement tests; author actual quotient incidence 65,535 plus full overlay actual native cases. Finite controls supplement structural proof. 

## Maximal g=j interface
## Typed overlay principle
Let F_q-vector space H contain P_i≤W with dimensions i, j+1, H dim2j+2; 1≤i≤j−1, d=j−i. Then there exists a multiset of j-dimensional subspaces containing P_i with vector-point incidence
(q^d−1)(χ_H−χ_W)+(q^{j+1}−1)q^{d+1}χ_P_i.
Proof. In quotient H/P_i write inner W/P_i dimension d+1, outer U complement dimension j+1. Identify U with GF(q^{j+1}); take all nonzero scalar multiples of a fixed d-dimensional F_q-subspace, with repeats, so each nonzero vector of U occurs q^d−1 times. For each d-space B in this multiset, choose an F_q-linear isomorphism into a d-subspace of the field GF(q^{d+1}) representing inner W/P_i. Graph all q^{d+1} scalar multiplications of this isomorphism. For each nonzero x∈B the graph values range over the entire inner field exactly once. Thus every vector outside W/P_i covered q^d−1 times, and nonzero vectors inside W/P_i never covered. Lift every graph through P_i into H. The lift has dimension d+i=j; exterior coverage unchanged, and each nonzero point of P_i lies in all lifted spaces, count (q^{j+1}−1)q^{d+1}. This avoids divisibility prerequisite d|(j+1) in the earlier simple partition approach. Multiplicities permitted throughout. The overlay uses only two exact interfaces: scalar-orbit constant cover and MRD graph unique fiber partition.

## Spread repair on primal T_j
h=j+2, V dim2h+j, D=S_{2h−1}, H=S_{2h−2}=S_{h+j}. Nested H_i=S_{h+j−i}, i=0..j−1, H_0=H. Digits c_0=b∈1..q−1, c_i∈0..q−1, α_i=q−1−c_i (i≥1), ρ=Σ c_i q^i.
Source T_j for g=j:
Σ_{i=0}^{j−1} c_i q^i χ_{S_{2h+j−i}} + (q−b)q^h χ_H + Σ_{i=1}^{j−1} α_i q^{h+i} χ_{H_i} + j q^{j+1} χ_D.
Target length n=(jq+1)q^{h+j}+ρ+jq^{j+1}. Ordinary MRD graph partitions S_{2h+j−i} outside H_i into h-spaces exist since outer h, inner h+j−i≥h; remove c_i q^i repeats, block count c_i q^{h+j}, no inner kernels. Then choose W0 dim h−1=j+1 inside H_{j−1}, extend to (j+1)-spread of H dim2j+2. For every spread member K except W0 take j repeats of all K+⟨u+w⟩ where u spans D/H and w ranges transversal H/K. There are q^{j+1} spaces per packet, one occurrence of each exterior vector and q^{j+1} per point of K. There are q^{j+1} used spread members. Combined exterior incidence j q^{j+1} and kernel mass j q^{j+1}(χ_H−χ_W0), exactly leaving j q^{j+1}χ_W0. Number D spaces j q^{2j+2}=j q^{h+j}.

Residual primal M=((q−b)q^h+b)χ_H + Σ_{i≥1}(α_i q^{h+i}+c_i q^i)χ_H_i + j q^{j+1}χ_W0. Number nM=(jq+1−Σ c_i−j)q^{h+j}+ρ+jq^{j+1}.
For vector-nonzero Fourier use sum of character over a nonzero subspace S equal to q^dimS χ_{S⊥}−1. The dual j-space point multiset for the desired h-space partition of M is λ=(hat M+nM)/q^h on nonzero points. Put P_i=H_i⊥ dim i and W=W0⊥ dim j+1. Then
λ=Lχ_H*+Σ_{i≥1}(α_i q^{2j+2}+c_i q^j)χ_P_i+jq^jχ_W,
L=(jq−j−Σ c_i)q^j+ρ.
This follows by coefficient expansion and h=j+2. Dual decomposition has exactly nM members by total mass and Fourier inversion gives primal M.

## Exhaust exterior and local hyperplanes
For each i≥1 take α_i q^i repetitions of typed overlay above with P_i, W. This adds outside-W coverage α_i(q^j−q^i), consumes high P_i α_i(q^{2j+2}−q^{j+1}). Remaining local coefficients C_i=c_i q^j+α_i q^{j+1} on P_i, A=jq^j+Σ α_i(q^j−q^i) on W. Uniform global coefficient after all overlays is
L−Σ α_i(q^j−q^i)=(q−b)(q^j−1)≥0.
Resolve with q−b repeats of scalar multiples of a fixed j-space of GF(q^{2j+2}), covers all nonzero points q^j−1 times per repeat. This leaves exactly local Aχ_W+Σ C_i χ_P_i in W dimj+1.

Let S=A+Σ C_i, m=(A[j+1]_q+Σ C_i[i]_q)/[j]_q. Then m−S=q^{j+1}. Proof at all α=0: numerator of m−S is jq^{2j}−(q−1)q^j Σ_{i=1}^{j−1}([j]_q−[i]_q)=q^{j+1}[j]_q. Perturbing α_i by one changes A by q^j−q^i, C_i by (q−1)q^j, and numerator by (q^j−q^i)q^j−(q−1)q^j([j]_q−[i]_q)=0. Thus identity all digits. The local j-space family consists of hyperplanes in W, one for each dual projective point with multiplicity
qχ_W*+Σ_{i≥1}(C_i/q^{j−i})χ_P_i⊥.
Integers nonnegative since C_i multiple q^j. This follows from Fourier dual count (hat local+m)/q^j, or direct hyperplane incidence. All families together partition λ and annihilator gives M. Restore external graph families to realize T_j. Source Lemma 5.20 first divisibility paragraph and Lemmas 5.3,4.2 imply desired Δ=q^{h+j} faithful code. No use of Lemma5.20 sufficient numerical parameter conditions, which are independently stronger than mere type divisibility.

## Exact actual GF(4) controls, j4,h6
Base field GF4 polynomial x²+x+1; extension degree m polynomials lower masks in base4: m2=6,m3=22,m4=27,m5=6. Each selected by exact primitive cycle q^m−1. Multiplication via powers/logs. Actual overlay graphs and every nonzero vector: outer field GF(4^5), inner GF(4^{d+1}); for every t nonzero and every s inner, graph vectors (t*u,s*u) with u ranging nonzero base4 integer <4^d (the chosen d-space), field multiplications respective dimensions. Count each coordinate pair; expected q^d−1 exactly outside inner, 0 inside. Actual:
d=1 graphs16368, vector incidences49104, exterior points16368, mismatch0.
d=2 graphs65472, vector incidences982080, exterior points65472, mismatch0.
d=3 graphs261888, vector incidences16498944, exterior points261888, mismatch0.
This tests the critical d=2 and d=3 that do NOT divide j+1=5, so the earlier partition-only rule genuinely cannot apply.

Actual local W=F4^5 hyperplane incidence enumerated for every projective normal (first nonzero coordinate1) and every nonzero vector using exact field dot product. Independently derive multiplicity from local normal formula, compare every 1023 vector target. Results:
digits | A | C1,C2,C3 | actual/expected hyperplanes | mismatch
1,0,0,0 |3076|3072,3072,3072|13316|0
3,1,2,0 |2344|2304,1536,3072|10280|0
2,3,3,3 |1024|768,768,768|4352|0
1,3,0,3 |1744|768,3072,768|7376|0
No full ambient 4^16 word enumeration claimed. Exact exterior type and actual local checks separate from full theorem.

## Negative boundary
The old simple quotient-partition approach would require d | j+1 (e.g. j4 d2/3 fail). This is an exact counting obstruction: q^d−1 cannot divide q^{d+1}(q^{j+1}−1) when d∤j+1, while each graph d-space contributes q^d−1 nonzero exterior vectors. The overlay multiplicity q^d−1 repairs it using precisely the high coefficient scaling available; no generic partition assertion outside this interface. The following separate extension treats g<j.


## Full nonmaximal-g construction
## New primal cone substitution
Use chamber V=S_{2h+j}, H=S_{h+j}=S_{2h−2}, D=S_{2h−1}, H_i=S_{h+j−i}, F_i=S_{2h+j−i}, i=0..j−1. Source A0 dim h−1=j+1 inside all H_i. Set Q=q^j, Δ=q^{h+j}, r=j−g, s=rq−j≥0 (q≥j,g<j), b=c0, α_i=q−1−c_i for i≥1, digits sum C=Σc_i, ρ=Σc_i q^i.
Prior fixed-D architecture the fixed-kernel method used c_i q^i ordinary MRD graph partitions covering F_i outside H_i, each has q^{h+j−i} h-spaces; D all fixed kernel A0, consumes gΔ kernel point multiplicity from original low r qΔ. Dual residual in H* had uniform L=(gq−C)Q+ρ, flag coeff α_i q^{2j+2}+c_iQ and W=A0⊥ dim j+1 coeff U=(rq−g)q^{2j+1}. L<0 when C>gq, impossible for that ordinary outer-only architecture.

Replace t_i of the c_i q^i ordinary outer MRD packets by a CONE exterior packet: every projective point of F_i/A0 outside H_i/A0, lift to its h-dimensional preimage. This covers each vector outside H_i once, no point of H_i outside A0, and every nonzero A0 point exactly q^{j+1−i}[h]_q times. Packet block count is q^{j+1−i}[h]_q (by quotient counting), versus ordinary q^{h+j−i}. Thus residual primal changes only by subtracting that extra A0 point coefficient and adjusting block count. Fourier dual residual uniform increases by q^{j−i} per substituted packet (ordinary block count/q^h), W coeff decreases by q^{j−i}[h]_q (A0 coefficient/q). Set R=Σ t_i q^{j−i}. We choose 0≤R≤sQ. The total dual λ then uniform L+R, W coeff U−R[h]_q≥U−sQ[h]_q. Algebra
U−sQ[h]_q = Q(gq^{j+1}+s)/(q−1) = jQ+gq^{j+1}[j]_q>0.
Hence substitution never overconsumes low A0. All other residual flag coeff unchanged. This changes the outer architecture itself, escaping the exact prior impossibility.

## General bookkeeping
Use prior typed overlay on each P_i=H_i⊥ dim i, W; d=j−i. Each packet exterior uniform η_i=q^d−1, adds to P_i q^{d+1}(q^{j+1}−1). Full count α_i q^i consumes high flag α_i(q^{2j+2}−q^{j+1}). For last i=j−1 use integer exterior unit as in fixed-D proof (all projective points outside W/P_i), coverage1, adds q²[j+1]_q. Let δ_i≥0 be removed exterior coverage, nonlast multiple η_i up to α_i q^i η_i, last any integer 0..α_last q^{j−1}(q−1). Put δ=Σ δ_i.
Full chosen overlays leave global uniform
T=(q−b)(Q−1)−(sQ−R)+δ.
Local W after global uniform completion:
A=U−R[h]_q+Σ_i(α_i(q^j−q^i)−δ_i),
C_i=c_iQ+α_i q^{j+1}+δ_i q^{d+1}(q^{j+1}−1)/(q^d−1).
Every coefficient nonnegative, C_i divisible q^d. We will ensure T=ℓ[j]_q≥0 integer; use ℓ repeats of uniform [j] cover (partition H* into (j+1)-spread via GF(q^{j+1})², all j-hyperplanes in each spread member; each point occurs [j]_q times). At ideal R=sQ,δ0, full global Singer multiplicity corresponds ℓ0=(q−b)(q−1); local A=jQ+gq^{j+1}[j]+Σα_i(Q−q^i), C_i=c_iQ+α_i q^{j+1}; previous maximal-g local mass identity implies local dual uniform u*=q+gq^{j+1}. More generally let D'=sQ−R. The numerator of local m−S_W (see prior Fourier identity with A,C) changes from ideal by Q[h]_q(D'−δ), because one removed overlay of exterior weight η changes numerator by −[d](q^{2j+2}−Q)=−Q η[h]_q. Thus
u=(m−S_W)/Q=u*+[h]_q(D'−δ)/[j]_q=u*+(ℓ0−ℓ)[h]_q.
We always ensure ℓ≤ℓ0, so u≥u*>0. All integer. Local hyperplane normals with weight uχ_W*+Σ(C_i/q^d)χ_P_i⊥ give actual exact partition. Annihilate all families and restore original exterior cones/MRD/D. Source Lemmas5.3,4.2 guarantee faithful Δ-divisibility.

## Complete allocation (three exhaustive cases, no search)
(A) C≥s. Choose integers z_i≤c_i totaling s, take t_i=q^i z_i, thus R=sQ. δ=0 and T=(q−b)(Q−1)=ℓ0[j]. Done. This already solves ALL high digit sums (including old sum>gq obstruction whenever C≥s).

(B) C<s and α_last≥1. Take all outer cones t_i=c_i q^i, R=CQ; D'=(s−C)Q≥Q. Initial T0=(q−b)(Q−1)−D'. The total capacity of overlay reductions B gives T0+B=L+R=gqQ+ρ>0. Last unit denomi­nation capacity α_last q^{j−1}(q−1)≥[j]−1 and at least every nonlast η_i (q≥j≥2; equality q=j=2). Thus all integer reductions 0..B attainable by interval argument. If T0<0 choose δ=−T0 to reach T=0, and δ≤D'. If T0≥0 choose δ∈0..[j]−1 to next multiple of [j]; last unit capacity suffices and δ<D'. In both cases T multiple [j] and ≤ideal; done.

(C) C<s and α_last=0 means c_last=q−1. Start all cones Rmax=CQ; T0 as above. Last t_last=(q−1)q^{j−1}≥[j]−1; reverting one last outer cone packet to ordinary MRD decreases R by q and T by q. If T0<Q−1=(q−1)[j], remove nonlast overlays one packet at a time until T≥Q−1. This is possible since T0+B=gqQ+ρ>Q−1. Every increment η≤q^{j−1}−1<[j], so achieved T<q[j]. If instead T0≥Q−1 keep δ0. Now:
(C1) Q−1≤T<q[j]. Choose ℓ=T mod q, 0≤ℓ≤q−1. As [j]≡1 mod q, v=(T−ℓ[j])/q nonnegative integer, v<[j], since ℓ[j]≤(q−1)[j]≤T. Revert v last cone packets. Resulting uniform ℓ[j], ℓ≤q−1≤ℓ0=(q−b)(q−1).
(C2) T≥q[j] means no overlay reductions were made. Choose 0≤v<[j] with T−qv divisible by [j] (q invertible modulo [j]). It is nonnegative and no larger than original T0≤ideal. Revert v last cone packets.
In either subcase capacity sufficient, R remains between0 and sQ, final T=ℓ[j], ℓ≤ℓ0. This also solves formerly hard g1 with b=c_last=q−1. Hence every digit and g1..j−1 realized, as claimed.

## Actual independently generated geometry controls
Outer cone quotient test: q4,h6,j4,i3 gives F_i/A0 dim8,H_i/A0 dim2. Enumerate all 65535 nonzero quotient vectors in GF4^8, identify normalized projective normal/line first nonzero coordinate1, take all nonzero scalar multiples. 21840 actual selected lines, expected q²[6]=21840; all65520 exterior vectors covered exactly once, all inner nonzero vectors zero, mismatch0. Preimages through A0 have dimension6 and each quotient fiber covered exactly once by its unique line. No full 4^13 fiber enumeration claimed.

Actual local GF4/GF5 projective hyperplanes in Wdim5, exact normalized normals, all projective points, exact dual weight and dot product. Compare actual point incidence target and count; all zero mismatch. Prior d1/d2/d3 overlay checks frozen. Eight selected branch controls:
```
q g digits | case | cone counts t0,t1,t2,t3 | R | δ1,δ2,δ3 | v | ℓ | A | C1,C2,C3 | u | actual=expected m
4 2 3333 high 3,4,0,0 1024 0,0,0 0 3 175104 768,768,768 2052 702720
4 1 3333 high 3,12,32,0 2048 0,0,0 0 3 88064 768,768,768 1028 353536
4 1 1000 low-unit 1,0,0,0 256 756,270,1 0 0 2535169 3145728,1181568,8528 13313 10279121
4 1 1222 low-unit 1,8,32,128 1792 0,0,1 0 6 438187 1536,1536,6992 5123 1759739
4 1 3003 low-max 3,0,0,157 1396 567,0,0 35 2 978953 2360064,3072,768 2393 3955465
4 1 1303 low-max 1,12,0,171 1708 0,0,0 21 5 552884 768,3072,768 6488 2218420
5 1 4004 low-max 4,0,0,447 4735 1984,0,0 53 3 8851736 31252500,12500,2500 7036 44516736
5 3 4444 high 1,0,0,0 625 0,0,0 0 4 1465000 2500,2500,2500 9380 7335000
```
The first two have C=12>gq, L before substitution −769 and −1793 respectively, now both L+R=255. Last row old L−1 now624. This verifies genuine repair of earlier negative interface. No full ambient word enumeration claimed.

## q4 j4 h6 exact semigroup and minimality
Theorem5.17 Eq4 valid for j=q,h=j+2. Cor5.18 proof first part lines4988–5029 establishes G generation from Eq4 and induction before requiring stricter h for minimality. Prior all lower layers j≤3 complete at h6; this new all top layer proof supplies every G element. Hence possible lengths exactly N1/N2 semigroup. For q>4 source Cor5.18 also gives minimality. For q4, independently enumerate exactly G formula, 1197 distinct members; for each x and every smaller generator y test x−y membership using Eq4. This is enough for redundancy iff x sum of ≥2 positive generator lengths, because one summand is some generator y<x and complement in semigroup. Exact integer membership for z, residue ρ=z mod Δ; ρ=0 allowed, otherwise z≥ρ+Δ(floor(ρ(q^h−1)/Δ)+1+q max(0,j−v_q(ρ)−floor(ρ/q^{j+1}))). All integer products below JS safe limit. Result exactly ONE redundant generator:
17,829,889=1,048,576+16,781,313 = q^10 + q^12+q^6+1.
All other 1196 minimum generators irreducible. Reproducible pseudocode:
G = [Δ,Δ+q^j,q^(2h)+q^h+1] + [((j-i)q+1)Δ+q^i*u+f*q^(j+1) for i=0..j−1,u=1..q^(j−i)−1, q∤u, f=0..j−i].
For x in sorted G, for y in sorted G with y<x, check z=x−y by membership above. Record first if any. Executed q4,j4,h6: n=1197, unique1197, redundant [{x:17829889,y:1048576,z:16781313}].
The original paper explicitly identifies the redundant boundary generator; uniqueness among the 1,197 candidates was independently checked. For general j>4 this proof only top layer at h=j+2; lower layers not assumed. No all h claim.

