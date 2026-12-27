# Likelihood-ratio extremal independence and matching coefficients of degree-two graphs

**Scope:** Only degree 2; classical coefficientwise extrema are prior; no all-degree conjecture or priority claim.

**Prior-work review (27 December 2026):** Davies et al. Conjectures1–2 coefficient ratios; Friedland–Krop–Markström Theorems2.1–2.2 already exact coefficientwise extrema. This strengthens to simultaneous likelihood-ratio order in degree 2. Primary source: https://arxiv.org/pdf/1508.04675.

# Degree-two coefficient ratio extrema — scoped strengthening

## Statement and scope
For every finite simple 2-regular graph G of order n≥3, its independent-set and matching coefficient sequences both satisfy the following likelihood-ratio ordering. For finite nonnegative sequences a,b padded with zeros, write a≼b when a_i b_j ≥ a_j b_i for every 0≤i<j. Both have positive coefficients on contiguous prefix supports. This entails every usual adjacent ratio comparison when denominators exist; the cross-product formulation also handles unequal degrees and zeros.

The upper extreme U_n consists of all C4 if 4 divides n; otherwise copies of C4 and one C_(4+r), r=n mod 4, except n=3 where U_3=C3. The lower extreme L_n consists of all C3 if 3 divides n; otherwise copies of C3 and one C_(3+r), r=n mod 3. Then I(L_n)≼I(G)≼I(U_n) and likewise M. Thus resolves the d=2 instance of Davies–Jenssen–Perkins–Roberts 2017 Conjectures 1 and 2 (where n divisible by 4); arbitrary n and both bounds are included. No claim for d≥3 or that the extremizers themselves are new.

## Prior
Primary: E. Davies, M. Jenssen, W. Perkins, B. Roberts, Independent Sets, Matchings, and Occupancy Fractions, https://arxiv.org/pdf/1508.04675 §9, pp.17–18, Conjectures 1 and 2, journal https://doi.org/10.1112/jlms.12056. They state maxima for adjacent coefficient ratios among d-regular n-vertex graphs with 2d|n. Their occupancy-fraction bounds are different.

Closest direct prior: S. Friedland, E. Krop, K. Markström, On the Number of Matchings in Regular Graphs, https://arxiv.org/pdf/0801.2256 Theorem 2.1 proves cycle polynomial product identity; Theorem 2.2, equations 2.12–2.18, EXACT same max/min decompositions for *coefficientwise* polynomial order (including all n≥4). Our only claimed increment is stronger simultaneous likelihood-ratio order, a proof transfer of their cycle exchange idea. Their Theorem 2.2 proof uses degree-2 cycle replacements and coefficientwise differences. It does not state or establish relative normalized coefficients monotonically. The paper's ratio search hit is unrelated asymptotic factorial ratio. No priority claim for identity, decomposition or coefficient extrema.

A proof of the Upper Matching Conjecture for large graphs, https://arxiv.org/abs/2004.06695, all large n coefficientwise. Recent Hexagon upper matching all but finitely many graphs https://hexagonmath.org/2612.04716v1 and aiXiv https://aixiv.online/abs/2612.07516 likewise coefficientwise. Prior search standard web/arXiv, aiXiv, Zenodo, EvidencePress, AIRR, TrureTuring, ProbXiv, Hexagon found no explicit ratio-order proof of this degree 2 result; indices incomplete so no world-first claim. The itsdavis/ProbXiv results on Davies et al. triangle-free independence ratio address a different conjecture (independence number / expected size rather than consecutive coefficient ratios).

## Exact proof
All graphs here are unions of cycles. The line graph of a cycle C_m is isomorphic to C_m, m≥3; disjoint unions preserve this, so matching and independent-set polynomial coincide.

Let Q_m(z)=I(C_m;z). Its coefficients are q_m(k)=m/(m−k) binom(m−k,k) for 0≤k≤floor(m/2) (k=0 gives 1). Indeed for k≥1 distinguish one chosen vertex of a cyclic independent k-set; count m choices of starting vertex and compositions of m−k unchosen vertices into k positive gaps; divide by k. For algebra extend Q_0=2,Q_1=1,Q_2=1+2z. The recurrence Q_m=Q_(m−1)+zQ_(m−2) follows from the coefficient formula or the two-state cyclic transfer matrix T=[[1,z],[1,0]] whose trace power enumerates cyclic occupancy with no consecutive ones. Its roots α,β satisfy α+β=1, αβ=−z, so Q_m=α^m+β^m. Hence the known FKM identity for m≥2l,
Q_l Q_(m−l)=Q_m+(-z)^l Q_(m−2l).
For m>2l, coefficient of Δ=z^l Q_(m−2l) divided by q_m(k) is zero for k<l and otherwise
(m−2l)/m × [k(k−1)…(k−l+1)]/[(m−k−1)(m−k−2)…(m−k−l)].
This follows from factorial coefficient forms m(m−k−1)!/[k!(m−2k)!]. Formula includes m−2l=1,2 with the algebraic definitions and has positive denominator throughout k≤floor(m/2). Each numerator factor increases and denominator decreases with k, so ratio is nondecreasing. For m=2l, Δ=2z^l only at last coefficient, likewise monotone relative to Q_m. If l even, q_l*q_(m−l) = q_m+Δ, so Q_m≼ Q_l Q_(m−l); if l odd, q_l*q_(m−l)=q_m−Δ, and Q_l Q_(m−l)≼Q_m. Last claim follows by expanding cross-minors (Δ_j/q_m(j)≥Δ_i/q_m(i)); zero tails and last possible zero cause no exception. Thus splitting any cycle m≥8 into 4,m−4 is monotone upward; splitting m≥6 into 3,m−3 monotone downward.

Convolution transport: if a≼b and c is a log-concave nonnegative finite sequence with contiguous support (in our application a,b positive from 0 and c a cycle), then a*c≼b*c. For i<j the desired cross minor equals
Σ_(s<t) (a_s b_t−a_t b_s)(c_(i−s)c_(j−t)−c_(j−s)c_(i−t)).
First factor ≥0 by order. Second is a Toeplitz TP2 minor. To see ≥0, if product on right positive then c indices i−t and j−s lie in support, and inner i−s,j−t lie between. Their sums equal and the inner pair is more balanced; consecutive ratios decrease by log concavity, so their product is at least outer product. If right product zero, immediate. q_m(k)/q_m(k−1)=(m−2k+2)(m−2k+1)/(k(m−k)) is decreasing over support: numerator decreases, denominator increases through k≤floor(m/2). Thus all cycle factors preserve the order; apply one at a time. Transitivity for these prefix sequences follows from monotonic ratios on common support and support containment implied by comparing i=0 to any j; all sequences have coefficient 0 equal to 1.

Upward reduction: repeatedly split m≥8 into 4,m−4; only lengths 3..7 remain. Replace odd-cycle pairs (3,3)→6, (3,5)→(4,4), (3,7)→(4,6), (5,5)→(4,6), (5,7)→(4,4,4), (7,7)→(4,4,6). This leaves at most one odd cycle. Replace (6,6)→(4,4,4), leaving at most one 6. If both odd and 6 remain, (3,6)→(4,5), (5,6)→(4,7), or (7,6)→(4,4,5). If remaining odd is 3 and there is a 4, replace (3,4)→7. The sole exception C3 itself is already optimal. All replacements preserve number vertices and increase order; finite determinant checks below. Endpoint U_n.

Downward reduction: repeatedly split m≥6 into 3,m−3, leaving only 3,4,5. Replace (4,4)→(3,5), (4,5)→(3,3,3), (5,5)→(3,3,4). These decrease non-3 component count, and all are downward order (reverse of table below). Endpoint L_n.

All finite replacements verified using adjacent cross minors (all prefix positive through respective support, max degree nondecreasing in upward direction; multiplying ratios gives all pairs). Exact all-pair verifier also included.

## Exact replay
{"count":15835,"brute":74,"checks":5241380,"table":[[[3,3],[6],["0","0","18"]],[[3,5],[4,4],["0","0","20","60"]],[[3,7],[4,6],["0","0","35","224","84"]],[[5,5],[4,6],["0","0","0","50","100"]],[[5,7],[4,4,4],["0","0","0","336","1260","280"]],[[7,7],[4,4,6],["0","0","0","420","3136","3136","392"]],[[6,6],[4,4,4],["0","0","0","336","1152","96"]],[[3,6],[4,5],["0","0","27","110"]],[[5,6],[4,7],["0","0","0","77","210"]],[[7,6],[4,4,5],["0","0","0","312","1456","420"]],[[3,4],[7],["0","0","14"]],[[3,3,3],[4,5],["0","0","81","270"]],[[3,3,4],[5,5],["0","0","70","300"]]]}
The table lists adjacent determinants a_i b_(i+1)−a_(i+1)b_i in upward direction; each row nonnegative. The checker independently builds cycle polynomials by recurrence rather than factorial algebra, enumerates every integer partition of n with parts≥3 through n=42, checks all pairs of coefficients and both extremes, and directly counts actual independent vertex subsets and matching edge subsets for every cycle type n=3..15. Total 15,835 partitions, 74 actual graphs, 5,241,380 determinant checks including finite replacement controls. All passed in V8. Not a computer-only proof: exact hand proof reduces to thirteen finite comparisons.

Reproduce in JS:
```javascript
function check(){
const conv=(a,b)=>{const c=Array(a.length+b.length-1).fill(0n);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)c[i+j]+=a[i]*b[j];return c};
const pol=[[2n],[1n]];
for(let m=2;m<=42;m++){let a=pol[m-1].slice(), b=pol[m-2];while(a.length<b.length+1)a.push(0n);for(let k=0;k<b.length;k++)a[k+1]+=b[k];pol.push(a)}
const product=p=>p.reduce((a,m)=>conv(a,pol[m]),[1n]);
const at=(a,k)=>a[k]??0n;
let checks=0;
function le(a,b){for(let i=0;i<Math.max(a.length,b.length);i++)for(let j=i+1;j<Math.max(a.length,b.length);j++){checks++;if(at(a,j)*at(b,i)>at(a,i)*at(b,j))throw Error('ratio fail '+i+','+j)}}
function* parts(n,lo=3){if(!n){yield [];return}for(let k=lo;k<=n;k++)for(const p of parts(n-k,k))yield [k,...p]}
function max(n){if(n===3)return [3];let r=n%4;return r?[4+r,...Array((n-4-r)/4).fill(4)]:Array(n/4).fill(4)}
function min(n){let r=n%3;return r?[3+r,...Array((n-3-r)/3).fill(3)]:Array(n/3).fill(3)}
let count=0,brute=0;
for(let n=3;n<=42;n++){const a=product(min(n)),b=product(max(n));for(const p of parts(n)){let c=product(p);le(a,c);le(c,b);count++;if(n<=15){let edges=[],start=0;for(const m of p){for(let k=0;k<m;k++)edges.push([start+k,start+(k+1)%m]);start+=m}
let I=Array(Math.floor(n/2)+1).fill(0n), M=I.slice();
for(let S=0;S<(1<<n);S++){let k=0,u=S;while(u){u&=u-1;k++}if(edges.every(([x,y])=>!(S>>x&1)||!(S>>y&1)))I[k]++;let used=0,ok=true;for(let i=0;i<n;i++)if(S>>i&1){let [x,y]=edges[i],mask=(1<<x)|(1<<y);if(used&mask){ok=false;break}used|=mask}if(ok)M[k]++}
for(let k=0;k<I.length;k++)if(I[k]!==at(c,k)||M[k]!==at(c,k))throw Error('brute fail');brute++}}}
const replacements=[[[3,3],[6]],[[3,5],[4,4]],[[3,7],[4,6]],[[5,5],[4,6]],[[5,7],[4,4,4]],[[7,7],[4,4,6]],[[6,6],[4,4,4]],[[3,6],[4,5]],[[5,6],[4,7]],[[7,6],[4,4,5]],[[3,4],[7]],[[3,3,3],[4,5]],[[3,3,4],[5,5]]];
let table=[];for(const [p,q] of replacements){let a=product(p),b=product(q);le(a,b);table.push([p,q,Array.from({length:b.length-1},(_,i)=>String(at(a,i)*at(b,i+1)-at(a,i+1)*at(b,i)))])}
return {count,brute,checks,table}}

console.log(check());
```

No peer review or worldwide-priority claim. Scope d=2, novelty conditional on wider literature; degree 2 coefficient extrema due FKM 2008, not new.
