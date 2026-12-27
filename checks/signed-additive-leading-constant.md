# Sharp leading coefficient for signed additive models and homogeneous monomial weights

**Scope:** Signed strict comparison type, not cardinality or equality-only spectra. k4 exact all h not proved.

**Prior-work review (27 December 2026):** Shin Theorems7.2/7.9 supply universal upper and exponent; matching lower coefficient k−1 is the scoped extension, with k3 exact. Zhang equality-only has a different invariant; no priority claim. Primary source: https://arxiv.org/html/2609.01690v1.

# Sharp leading constant for full signed additive-table and monomial-order integer weights
Date 2026-12-23 UTC. Distinct additive-combinatorial theorem. Prior correction: the initially rediscovered extreme-ray compression upper bound is *already known* (Shin 2026). New result is matching leading coefficient in h for every fixed k, with exact k=3 and explicit k=4 lower polynomial. No remote/contact/publication. Parent audit pending.

## Exact definitions and theorem
Let S_k(h) be least diameter D such that any increasing real tuple A of k elements has increasing integer tuple B starting at 0 with diameter <=D that preserves signs (negative, zero, positive) of every comparison of two equal-length sums of at most h terms, repetitions allowed, under increasing correspondence. It suffices to test exactly h terms by adding equal copies to both sides. This is complete ordered addition-table type, NOT merely equality profile or cardinality. Also W_hom_k(h), as Henry Shin Theorem7.9, is least maximum weight needed to model every monomial order in k variables by nonnegative integer weights minimum0, strictly preserving comparisons among monomials of equal degree <=h.

For every fixed k>=3, as h→infinity,
S_k(h)/(h^{k-2})→k-1,
W_hom_k(h)/(h^{k-2})→k-1.
Universal upper S,W<= (k-1)h^{k-2} is prior Shin 2026. New matching lower uses explicit ordered type (and a generic perturbation for monomial order) below. For k=2 both are 1; for k=3,h>=2 both exactly 2h-1. For k=4,h>=2 the lower is exactly 3h²-2h+1, giving sharp leading constant; universal equality at h=2,3,4,5 independently checked (not all h proved).
No improvement to Nathanson's cardinality-only N(h,k) or Zhang's equality-only H_k(h) is asserted.

## General lower witness with k>=4
Write m=k-1>=3, gaps g=(a,b,c,...), all positive. A balanced comparison vector z∈Z^k has sum0, mass sum positive entries. In gaps its normal r has coefficients r_j=sum_{i>=j} z_i for j=1..m; inverse z=(-r_1,r_1-r_2,...,r_{m-1}-r_m,r_m). Transfer mass = (|r_1|+sum |r_j-r_{j+1}|+|r_m|)/2. A normal of mass<=h represents an actual comparison of h-term sums as positive vs negative z multiplicities, padded equally if needed.

Define m integer normals:
r1=(1,-(h-1),0,...,0);
r2=(-(h-1),1,1,0,...,0);
for j=3..m-1, r_j has -(h-1) at coordinate j and +1 at j+1, zero elsewhere;
r_m=(h-2,h-1,h-2,...,h-2,-1), with first two entries h-2,h-1, middle entries h-2, last -1. In m=3 this is (h-2,h-1,-1).
Each mass exactly h (by displayed total variation; last row for m>=4 varies 0→h-2→h-1→h-2→-1→0, total2h; for m=3 omit middle h-2, still2h). Their sum is the unit vector e_2 on b: first coordinate 1-(h-1)+(h-2)=0; second -(h-1)+1+(h-1)=1; third and subsequent interior coordinates 1-(h-1)+(h-2)=0; last +1-1=0. (For m=3 last coordinate is r2's +1 balanced by final -1.)

Take g*_2=b*=m, a*=(h-1)m+1; c*=(h-1)a*-b*+1=h(h-2)m+h. For j>=4 choose g*_j=(h-1)g*_{j-1}+1. Positive for h>=2. All r_i·g*=1: first two and chain by definition, last by summing all r_i (result b*=m). Form integer A* with these consecutive gaps starting0.

Any integer model preserving these signs must satisfy r_i·g>=1 (integral positive) for all i. Sum forces b>=m. First row a>=(h-1)b+1>=a*. Second gives c>=(h-1)a-b+1>=((h-1)^2-1)b+h=h(h-2)b+h>=c* (coefficient nonnegative h>=2). Each later coordinate lower bounded recursively by (h-1)previous+1, so all gaps >=g*_j. Thus its diameter >=D_{h,k}=sum_j g*_j, exactly achieved by A* itself for its full signed type. For fixed m>=3 the final gap has leading term m h^{m-1}, all earlier gaps O_m(h^{m-2}); hence D_{h,k}=m h^{m-1}+O_m(h^{m-2}). Comparing prior universal upper m h^{m-1} proves sharp leading coefficient m=k-1. For m=3 D exactly 3h²-2h+1. For m>=4 this is a lower polynomial, not exact universal bound.

## Monomial consequence
Perturb A* slightly within its strict r_i>0 region so all homogeneous comparisons of degree<=h are distinct (finitely many hyperplanes avoided) and tuple still increasing. Translate weights by constant if necessary to make all strictly positive; this does not change equal-degree comparisons. Choose generic linearly independent over Q to define monomial order by dot product, or break ties lex; positivity ensures well-order because bounded weight gives finite set of nonnegative exponents. Any integer vector representing this monomial order through homogeneous degree h must preserve selected signs and the degree-one variable order. Normalize minimum0 (as required by W_hom definition), hence same lower bound on maximum weight. Prior Theorem7.9 upper matches leading constant. No assumption that the perturbation itself attains exact D; only lower necessary.

## Exact k=3
For h>=2 take gaps (a,b)=(2h-3,2). Normals (1,-(h-2)) and (-1,h-1) have masses <=h and evaluate1. Sum gives e_b, forcing b>=2, then a>=(h-2)b+1>=2h-3. Thus min diameter of that signed type is2h-1. Generic perturbation gives same lower for monomial weights.
For universal upper: sign-changing comparison normals in 2 gap coordinates are (p,-q) or negative, p,q>0, p+q<=h. Their rays are primitive (q,p) with p+q<=h; include coordinate axes whose primitive sum1. These partition positive cone into rays and open wedges; on ray take primitive integer point (diameter<=h). In wedge between consecutive rays, sum their primitive integer vectors lies strictly interior and diameter = sum of their individual coordinate sums, each <=h. They cannot both have sum h: normalize first coordinate as fraction u/h; if two distinct fractions p/h<q/h both have denominator h in lowest terms, then 1<=p<=h-2 and p/h<p/(h-1)<=(p+1)/h<=q/h, strict at right since p<h-1, giving an intermediate ray of height<=h-1, contradiction. Therefore consecutive ray sum<=2h-1. Same universal upper for W_hom by Shin's real ordered comparison realization of finite monomial data (or apply to finite strict comparison cone), so both exact. h=1 trivial k-1 (ordinary ordering), no 2h-1 assertion there.

## Prior upper proof (independently rediscovered, expressly not new)
Nathanson arXiv:2505.20998, JNT 2026 Thm8 had N(h,k)<4(8h)^{k-1}, but superseded by Henry Shin *Iterated-sumset spectra: The complete exponent law and its rank geometry* https://arxiv.org/abs/2609.01690 (Sep 2026). Theorem7.2, Corollaries7.4/8.8 prove exact (k-1)h^{k-2} ordered-type upper and sharper rank/birth filtration. Theorem7.9 gives W_hom lower 1+h+...+h^{k-2}, upper (k-1)h^{k-2}; leading coefficient gap 1 vs k-1. Our lower closes this gap for every fixed k. No firstness assertion after additional searches.
For context Zhang *Sharp order-preserving integer models for short additive equalities* arXiv:2609.08915v2, Dec2026, equality-only profile under increasing input correspondence (explicitly permits changes in comparison sign of unequal h-sums), H4(q)=q(q+1), H5(q)=q²(q+1). Different invariant, not contradicted. Four-point cardinality-only exact compression arXiv:2610.02216v2 also prior; unrelated to strict-order lower. Gowers/Rajagopal 2026 GPT5.5-assisted polynomial-in-k bounds at fixed h concern possible cardinality, not signed profiles. Do not represent any of these stronger known results as ours.

For independent completeness the upper argument we rederived before finding Shin: let d=k-1 gaps. Normal r of transfer mass<=h lies in h convex hull of 0 and ±interval indicators, by decomposing balanced z into <=h differences of unit vectors. A square matrix with each row ± consecutive interval indicator has determinant 0,±1: perform simultaneous adjacent column difference (new column j=old j-old j-1 for j>1); then each row at most two nonzero ±1, opposite signs if two, so induct by expanding row of <=1 entry or observe all row sums zero. By multilinearity, if d-1 rows from scaled convex hull and final all-ones row interval, absolute determinant<=h^{d-1}.
Take rational pointed cone of all normals' signs weakly matching A, exact equalities where r·g=0, gaps nonnegative. Its section sum gaps=1 compact; extreme rays generate C. At extreme ray active normals span codimension1 even when C lower dimensional: otherwise some nonparallel vector annihilating them permits small +/- perturbation satisfying all inactive strict constraints, contradicting extreme. Cofactor vector of d-1 independent active integer rows is a nonzero integer vector on ray up to sign; orient nonnegative. Sum coordinates = determinant after adjoining all-ones row up to absolute sign, bounded h^{d-1}; primitive ray no larger. Pick at most dim C extreme rays linearly independent spanning its linear span; their sum satisfies every prescribed strict sign since any linear form with nonzero value at original g is not identically zero on span and nonnegative on all these rays, hence positive on at least one. Sum positive gaps; translate first coordinate0. Diameter <=(k-1)h^{k-2}. This is an independent rediscovery of prior Shin result, not novelty.

## Actual exact controls
General witness checks in V8 BigInt for h=2..50 and m=3..12 (490 parameter pairs): generated actual z from each r, checked sum0, transfer mass<=h, dot against original A=1 exactly, and sum normals=e_b. All PASS. h>=2 formula no rounding. For k4 full ordered type control by explicit actual sum ranks from all sorted normalized quadruples with diameter<=3h² (prior upper ensures complete). Results:
h2 inputs220 types25 max min diameter9;
h3 inputs2925 types233 max22;
h4 inputs17296 types957 max41;
h5 inputs67525 types3789 max66.
Separate primitive transfer-normal sign-profile enumeration exactly same counts and maxima. No exact all-h k4 upper inferred from four cases.
Reproducible direct sum ranking:
```js
for(let h=2;h<=5;h++){
 let U=[];for(let i=0;i<=h;i++)for(let j=0;j+i<=h;j++)for(let k=0;k+i+j<=h;k++)U.push([i,j,k]);
 let types=new Set,max=0,inputs=0;
 for(let d=3;d<=3*h*h;d++)for(let a=1;a<d-1;a++)for(let b=a+1;b<d;b++){
 let vals=U.map(([i,j,k])=>i*a+j*b+k*d),v=[...new Set(vals)].sort((x,y)=>x-y),map=new Map(v.map((x,i)=>[x,i])),sig=vals.map(x=>map.get(x)).join(",");
 if(!types.has(sig)){types.add(sig);max=d}inputs++;
 }console.log(h,inputs,types.size,max)
}
```
This ranks actual h-sums with multiplicity order (not just equality partitions). Signature fixes comparisons including ties; processing diameters ascending obtains minimum per type.
