# All-stride exact unimodality at extreme nonzero residues



## Primary problem and prior
Connelly, Ito, Martinez, Shevchenko and Yang, "Unimodality of q-Fibonomial coefficients for small cases", arXiv:2605.12822v1, https://arxiv.org/html/2605.12822v1, Conjecture 5.4 (§5.2). Ordinary q-integers [a]=1+x+...+x^{a-1}, dilated [b]_{x^r}. Conjecture sufficient if some a_i divisible by r or b<=1+sum floor(a_i/r); claims necessity for k<=3 or r<=3. Pacheco (MathDB 5 Sep 2026, https://mathdb.com/p/vc23e6574731/unimodality-conjecture-for-products-of-q-analogs) supplies full sufficiency via quotient identity; Patel gives r=3 six factor counterexample. TrureTuring proves k<=3 necessity, https://the-omega-institute.github.io/trureturing-mdbook/Blueprint/D5/S3/Combinatorics/Polynomials/QProductSmallNecessity.html. Critically, Luminary LO-2026-0290 by Scott Schubr, DOI 10.5281/zenodo.24692464, 30 Nov 2026, https://research.luminaryoddities.org/LO-2026-0290, already proves full stride 2 and 3 exact classifications. Our independently derived initial r2/r3 theorem is therefore exact prior, not new. We now prove a general arbitrary-r extension for residue lengths restricted to 1 or r−1, beyond r3. Searches for this exact family with r−1 residue, stride four, arbitrary stride, and Connelly/Pacheco/Schubr, including AIRR, EvidencePress, aiXiv, Zenodo, Luminary and TrureTuring, found the above r2/r3 and k<=3 results but no matching arbitrary-r formula. This is not a proof of priority. For r4, only residues 1 and 3 are allowed, not residue2.

## Theorem
Let r>=3, k>=1, a_1,...,a_k,b positive integers. Assume every ordinary length has residue either 1 or r−1 mod r. Set T=sum floor(a_i/r), t=# of a_i with residue r−1, u=floor(t/2), C=(r−2)u, h=floor(C/r). Then P(x)=prod [a_i]_x [b]_{x^r} is weakly unimodal if and only if
    b <= T+2h+1 = T + 2 floor((r−2)floor(t/2)/r)+1.
If ordinary factors include an r-divisible length, the known stronger unconditional sufficiency applies, outside the no-divisible theorem restriction. At r3 the formula is b<=T+2 floor(t/6)+1, exactly known Schubr. At r>=4 the theorem gives an exact all-lengths and all-factor-count class, including infinite improvements over the original sufficient bound. All coefficients nonnegative and P reciprocal by definition. Since reciprocal, unimodality is equivalent to nonnegative adjacent differences on the first half (including weak midpoint). Necessity proof gives a precise difference −1 at a computed index.

## 1. Technical basics
Let degree d polynomial be symmetric unimodal, extended by zero outside support; its coefficients are weakly decreasing in distance from d/2. Such polys decompose into nonnegative centered intervals. Product of symmetric unimodal polynomials is symmetric unimodal by multiplying each centered interval pair (triangle/trapezoid coefficients). A sum of such polys with common center is also symmetric unimodal. This elementary closure is prior.

Identity
    [r−1]^2 = x^{r−2}+[r][r−2]
holds by multiplying (1−x)^2: both sides have numerator (1−x^{r−1})² (easy algebra).
For even t=2u, let A=[r−1]^{2u}. Raising identity to u gives
    A/[r] = Q(x) + x^C/[r],
    Q=sum_{l=1}^u binom(u,l)x^{(r−2)(u-l)} [r]^{l−1}[r−2]^l.
If u=0, Q=0. If u>=1, every summand is symmetric unimodal about common center C−(r−1)/2, as its endpoints are (r−2)(u−l) and 2C−r+1−(r−2)(u−l). Q has support every integer in [0,2C−r+1] with coefficient >=1, since l=u term is a product of contiguous positive interval polynomials with constant1. If r=3,u=1 then degree bound 0, valid. Degree 2C−r+1 is not negative for u>=1,r>=3.

Writing Q_j=[x^j]Q, the adjacent difference of P_{even}=A[b]_{x^r} is
    D_j=[x^j](1−x)P_{even}
       = Q_j−Q_{j−rb} + [x^{j−C}](1−x) sum_{i=0}^{b−1} x^{ri}.
Thus last term is +1 at j=C+ri, −1 at j=C+ri+1 for i=0,...,b−1, zero otherwise (r>=3). Before midpoint j<=C+r(b−1)/2, midpoint of j and j−rb is j−rb/2<= C−r/2 < center of Q. Hence distance of j from Q center is not larger than distance of j−rb, and Q_j>=Q_{j−rb}. This argument includes indices outside support (extend with zeros).

## 2. Even t sufficiency for T=0
For b=1 trivial (ordinary factors only). If b>=2, write b=2v or 2v+1, v>=1. The asserted inequality is v<=floor(C/r), so u>=u0=ceil(rv/(r−2)). Because additional ordinary factors preserve unimodality, it suffices to prove at u=u0. Then C=rv+delta with integer 0<=delta<=r−3 (ceil property). h=v. The negative term in D_j occurs only when j≡C+1 mod r and j>=C+1. Up to midpoint:
- odd b=2v+1: j <= C+rv=2rv+delta < rb, so every index including negatives satisfies j<rb.
- even b=2v: midpoint j<=C+rv−r/2=2rv+delta−r/2. Any negative index >=rb=2rv would be at least 2rv+delta+1 (because delta+1<r), impossible. Therefore every negative index under consideration satisfies j<rb in both cases.

The smallest negative residue index j=C+1+ri with j>deg Q=2C−r+1, i>=0, is
    L_e=C+1+r floor(C/r)=C+1+rv.
Indeed require ri> C−r, i>=floor(C/r); u>=1 makes this nonnegative. For both odd/even b, midpoint j<=C+rv=L_e−1. Every negative index before midpoint therefore lies within positive support of Q. Since it also satisfies j<rb, Q_{j−rb}=0 and Q_j>=1 offsets the −1. All other indices have D_j>=0 by symmetry argument above. Proves even sufficiency; odd t follows by an additional factor [r−1].

## 3. Necessity for T=0
Suppose b>=2h+2.
Even t=2u (allow u=0): L_e=C+1+rh. This is above Q support (Q=0 when u=0), because C−rh<=r−1 implies L_e>=2C−r+2. It is strictly below rb because C<=rh+r−1 implies L_e<=2rh+r<r(2h+2). Also L_e<=center C+r(b−1)/2 since r/2>=1. It is a negative residue term j=C+1+rh (h<b), giving D_{L_e}=−1 as both Q terms vanish.

Odd t=2u+1: A/[r]=[r−1]Q+x^C[r−1]/[r]. Let Q'=[r−1]Q, degree 2C−1 when u>=1, zero when u=0. Then
    (1−x)P=Q'(x)(1−x^{rb}) + x^C(1−x^{r−1}) sum_{i=0}^{b−1}x^{ri},
since [r−1]/[r]=(1−x^{r−1})/(1−x^r). At index L_o=C+r−1+rh, both Q' terms vanish: L_o>=2C, since C−rh<=r−1; L_o<=2rh+2r−2<rb. Residual gives −1 (h<b). Center P=C+(r−2)/2+r(b−1)/2 >= C+rh+r−1=L_o. Thus failure before or at center. A drop before/at center forces nonunimodality by reciprocal symmetry (no exceptional endpoints).

## 4. General quotient parts T
Known Pacheco identity for a>r,b>=2:
    [a]_x[b]_{x^r}=[a+r(b−1)]_x + x^r[a−r]_x[b−1]_{x^r}.
Proof expand geometric sums, or multiply (1−x)(1−x^r). Applying one unit reduces T by1 and b by1, residues/t unchanged. The first summand times all other ordinary q-integers is ordinary symmetric unimodal; shifted second summand has identical center, as its unshifted degree is total degree−2r. Sufficiency follows inductively on T from T=0 (if b=1 immediately ordinary, otherwise whenever T>0 choose a with a−r>0).

For necessity, assume b>=T+2h+2, and set j=rT+L, L=L_e or L_o from §3. The predicted drop is exactly −1. When T>0 choose a>=r+1; R product of other ordinary factors with degree d_R. Total ordinary degree D_A=rT+t(r−2). We have L>=t(r−2)−r+2 by §3 for both parities (even L>=2C−r+2, odd L>=2C, exactly D_Abase−r+2). Consequently j>=D_A−r+2 and d_R+1=D_A−a+2<=D_A−r+1<=j. On other side j<=rT+2rh+2r−2, since both L_e and L_o bounded by 2rh+2r−2 (r>=3). The first ordinary interval has highest index a+r(b−1)−1 >= rT+2rh+2r, so j<=that endpoint. Therefore both coefficient windows j−1 and j of R[a+r(b−1)] include every coefficient of R: R degree <= j−1, and j <= long interval end; contribution to adjacent difference zero. Second summand gives the same adjacent difference of reduced input at j−r=r(T−1)+L. All inequalities preserved, and b−1>=T−1+2h+2. Iterate down to T=0 to get −1. Finally full P midpoint = rT + base midpoint evaluated at b−T, because ordinary exponents increase by rT and stride length by rT. So 2j<=deg P; reciprocal nonunimodality. This completes iff theorem for all residues1/r−1, all r>=3.

## 5. Scope and useful examples
r4,t=4,T=0: b<=3 exactly (source example of four [3] factors b2 is known; the exact threshold for arbitrary t and b here is stronger). r>=4,t=4,T=0: C=2(r−2)>=r gives h>=1, hence b<=3. Indeed b3 works for every r>=4, and b4 fails; sharp infinite family. For t=2 or3 and any r≥3, h=0, agrees with at-most-three-factor necessity. For fixed r and many t, b_max−T approximately (r−2)t/r. Outside residue hypothesis: for r4, seven 2s and two 3s, b=3 is unimodal despite the extreme-residue formula with other residues improperly ignored predicting b<=1. The full mixed intermediate-residue classification remains open. No q-Fibonomial unrestricted theorem, no firstness claim.

## 6. Exact direct replay (Node.js or hosted JS)
const assert=(x,m)=>{if(!x)throw Error(m)};
const mul=(A,n,stride=1)=>{let B=Array(A.length+stride*(n-1)).fill(0n);for(let i=0;i<A.length;i++)for(let j=0;j<n;j++)B[i+stride*j]+=A[i];return B};
const uni=P=>{for(let j=1;j<=Math.floor((P.length-1)/2);j++)if(P[j]<P[j-1])return false;return true};
const test=(r,A,b)=>{let Q=[1n];for(let a of A)Q=mul(Q,a);let P=mul(Q,b,r),T=A.reduce((s,a)=>s+Math.floor(a/r),0),t=A.filter(a=>a%r===r-1).length,C=(r-2)*Math.floor(t/2),h=Math.floor(C/r),good=b<=T+2*h+1;assert(uni(P)===good,JSON.stringify({r,A,b,T,t,C,h}));if(!good){let L=C+(t%2?r-1:1)+r*h+r*T;assert(2*L<=P.length-1&&P[L]-P[L-1]===-1n,'drop');}return good};
let count=0,positive=0,negative=0,pure=0,mixed=0;
for(let r=3;r<=18;r++)for(let t=0;t<=42;t++){let A=Array(t).fill(r-1),H=2*Math.floor((r-2)*Math.floor(t/2)/r)+1;for(let b of new Set([1,Math.max(1,H-1),H,H+1,H+2,H+7])){let good=test(r,A,b);count++;pure++;if(good)positive++;else negative++;}}
let rng=124884;const rand=n=>{rng=(Math.imul(rng,1664525)+1013904223)>>>0;return rng%n;};
for(let i=0;i<2400;i++){let r=3+rand(12),k=1+rand(15),A=Array.from({length:k},()=>r*rand(5)+(rand(4)<2?1:r-1));let T=A.reduce((s,a)=>s+Math.floor(a/r),0),t=A.filter(a=>a%r===r-1).length,H=T+2*Math.floor((r-2)*Math.floor(t/2)/r)+1;for(let b of new Set([Math.max(1,H-1),H,H+1,H+2])){let good=test(r,A,b);count++;mixed++;if(good)positive++;else negative++;}}
let bad=[2,2,2,2,2,2,2,3,3];let Q=[1n];for(let a of bad)Q=mul(Q,a);assert(uni(mul(Q,3,4)),'outside control expected true');
console.log(JSON.stringify({count,pure,mixed,positive,negative,outside:bad,status:"PASS"}))

Actual output (16.5 seconds):
{"count":13561,"pure":3996,"mixed":9565,"positive":6697,"negative":6864,"outside":[2,2,2,2,2,2,2,3,3],"status":"PASS"}

13,561 exact full coefficients comparisons at tested b near the threshold, 3,996 pure residue cases, 9,565 mixed large quotient cases; 6,864 failures each confirmed at analytically specified drop index with exact −1 and first-half condition; 6,697 positives. One outside-residue control. Random mixed tests generated by seeded LCG (not all possible inputs). Proof is analytic, not derived solely from samples.

## Prior-work and claim scope
Connelly et al. Conj5.4; Schubr LO-2026-0290 publishes complete stride 2/3 classification; prior sufficiency and small number factors credited. New scope arbitrary r≥4 with lengths only residues1 or r−1.

r2/r3 classification known; not all intermediate residues or q-Fibonomial conjecture; historical priority unconfirmed.
