# Uniform recovery of strong coupon-count dominance at large sample sizes

**Scope:** Positive probability vectors, large sample condition; earlier finite refutation and family known. No optimal dimension dependence or global conjecture claim.

**Prior-work review (27 December 2026):** Zoroa et al. strong PMF dominance conjecture, TrureTuring four-label five-draw counterexample and parametric family prior. New uniform sufficient threshold and simultaneous n→∞ small-mass obstruction, not prior counterexample. Primary source: https://arxiv.org/abs/1608.00155v1.

# Coupon strong dominance: quantitative uniform large-sample restoration and order-sharp obstruction
Research note, 24 December 2026.

## Primary and priority
N. Zoroa, E. Lesigne, M. J. Fernández-Sáez, P. Zoroa, J. Casas, *The coupon collector urn model with unequal probabilities in ecology and evolution*, J. R. Soc. Interface 14 (2017) 20160643, DOI https://doi.org/10.1098/rsif.2016.0643; published full text https://pmc.ncbi.nlm.nih.gov/articles/PMC5332560/ §6 establishes ordinary stochastic order by Robin Hood transfers, §7 Definition 7.2 and following unnumbered conjecture stronger PMF one-threshold order. Original https://arxiv.org/abs/1608.00155v1 §8 Definition 8.2. Distinct count Y_n in n IID draws from a fixed N-label probability vector. If p≺q (decreasing prefix sums), conjectured existence of c with P_p(Y_n=k)≤P_q(Y_n=k) for k≤c and ≥ for k>c. Original proved n=2,3 all N and n=4,N≤5.
TrureTuring PRIOR (not our theorem): https://the-omega-institute.github.io/trureturing-mdbook/Problems/op-zlfzc1608dom.html and https://the-omega-institute.github.io/trureturing-mdbook/Blueprint/D5/S3/Analytic/Probability/StrongDominanceRefutation.html (public Nov 2026; Lean std3). Positive N=4,n=5 counterexample p=(48,48,2,2)/100 and q=(50,46,3,1)/100. The same parameter family p_t,q_t is already in that prior work with n=5, all 0<t≤1/100. Our new contribution is the uniform eventual restoration with explicit dimension/minimum-probability bound, and sharp-order obstruction by simultaneous t→0,n→∞ in that known family, not rediscovery of original refutation. Their dossier specifically lists extensions to other n and additional sufficient hypotheses as open. Search queries for coupon strong dominance asymptotic eventual majorization pointwise, single crossing, fixed n, and AI repositories TrureTuring, AIRR, EvidencePress, Machina Mathematica, aiXiv, Zenodo returned primary source and TrureTuring prior but no matching quantitative eventual theorem. Search not exhaustive; no world-first guarantee. The cited Anceaume et al. generalized coupon collector J Appl Prob 2016 addresses ordinary waiting-time tails, uses "strong stochastic order" for ordinary tail comparison, not PMF one-crossing: https://www.cambridge.org/core/journals/journal-of-applied-probability/article/abs/optimization-results-for-a-generalized-coupon-collector-problem/64B0BB3F8735AF0957F7F22124B0E574.

## Theorem A (stronger than eventual one crossing)
Let N≥3, q,p positive probability vectors with p≺q. Let η=min_i q_i>0. If integer n≥2 obeys (1−η)^(n−2)<1/[2(N−2)], then for every k=1,...,N−1,
P_p(Y_n=k)≤P_q(Y_n=k), and P_p(Y_n=N)≥P_q(Y_n=N).
All these inequalities are strict if p is not a permutation of q. Thus the conjecture's conclusion holds with c=N−1 on this explicit uniform domain. For N=2 the conclusion holds by convexity of a^n+(1−a)^n for all n≥2, and N=1 trivial equality. The n scaling sufficient is O(log N /η); no claim optimal dimension dependence.

### Proof
The Hardy-Littlewood-Pólya theorem factors p≺q into a finite sequence of permutations and pair balancing operations. Each pair (a,b), a≥b≥η, is replaced by (a−h,b+h) with 0≤h≤(a−b)/2, up to a swap. All intermediate entries ≥η. We prove strict result for any h>0; chain summation gives result, with a nontrivial transfer necessary unless permutations only.

Set M=N−2, outside weights w_1,...,w_M≥η. Let z mark draw count and x mark distinct occupied labels. For unnormalized weights v_i, the exponential generating function of weighted sequences is ∏[1+x(e^{v_i z}−1)]. For pair alone, coordinate zero unchanged, coefficient x changes by −δ(z) and x² by +δ(z), where
δ(z)=e^{az}+e^{bz}−e^{(a−h)z}−e^{(b+h)z}.
This follows by expansion: pair total a+b unchanged, so coefficient x² has exactly opposite difference. Full new-minus-old PGF at n draws is n![z^n] x(x−1) δ(z) ∏_{i=1}^{M}[1+x(e^{w_i z}−1)]. Define G_r=n![z^n x^r] δ(z) ∏outside, r=0,...,M, and G_{−1}=G_{M+1}=0. PMF difference at k is G_{k−2}−G_{k−1}. Thus sufficient G_0>0, G_r>G_{r−1} all 1≤r≤M; k=N then G_M>0.

Second derivative integral:
δ(z)=∫_0^h [z e^{(a−u)z}−z e^{(b+u)z}]du
     =z² ∫_0^h ∫_{b+u}^{a−u} e^{tz} dt du.
Integral is nonnegative, has positive region measure for h>0; t∈[b,a] and t+∑ w_i≤1−b<1. Put m=n−2. Define W_A(t) for A⊆[M] as total weight of words of length m in alphabet {0}∪A, weights t,w_j, in which every label in A occurs at least once (null 0 need not). Then n![z^n]δ(z)∏_{j∈A}(e^{w_jz}−1)
=n(n−1)∫∫ W_A(t) dt du.
In particular G_r=n(n−1)∫∫ ∑_{|A|=r} W_A(t) dt du, G_0>0 since t≥b>0. It remains to prove strict increase of sums W_r(t).

Set X=(1−η)^m. For each B of size r≥1, write S_B=t+∑_{j∈B}w_j. W_B(t)≥S_B^m−∑_{j∈B}(S_B−w_j)^m≥(1−rX)S_B^m, since w_j≥η and S_B≤1. This is ordinary sum-of-weights union bound over missing labels (not independence). For any A⊂B with |A|=r−1, W_A(t)≤S_A^m=(S_B−w_{B\A})^m≤XS_B^m. Hence W_B≥(1−rX)/X W_A. Sum over all incidence pairs A⊂B. Each B counted r times and each A counted M−r+1 times, to give
r W_r(t)≥[(1−rX)/X](M−r+1)W_{r−1}(t).
If X<1/(2M), then (M−r+1)/(r)*[(1−rX)/X] > (M−r+1)(2M−r)/r ≥1, because M−r+1≥1 and 2M−r≥r. W_0(t)>0, induction W_r>W_{r−1} hence G_r>G_{r−1}, proves theorem. Positivity and strictness are preserved inside integral since it has positive measure. Handles real probabilities, not discretized. For N=3 M=1 threshold X<1/2 gives same argument. n bound forces m large enough, no artificial additional n≥N restriction needed.

Equivalent simple sufficient integer bound n≥ 3+floor(log(2(N−2))/[-log(1−η)]) (strict threshold). Can use n≥3+floor(log(2(N−2))/η) as more conservative.

## Theorem B (order-sharp lower bound for the original strong order at N=4)
For fixed c=1/100 and all sufficiently large integers n, choose t=c/n, p_t=(1/2−2t,1/2−2t,2t,2t) and q_t=(1/2,1/2−4t,3t,t). These are the *same parametric family* used in the prior AI finite n=5 refutation; new simultaneous asymptotic extension. Entries positive, displayed in descending order for small t, prefixes of p: 1/2−2t,1−4t,1−2t; q:1/2,1−4t,1−t; thus p≺q and η=t. Yet Δ_2=P_p(Y_n=2)−P_q(Y_n=2)>0 and Δ_3<0 for all sufficiently large n. No single threshold exists. Consequently any uniform sufficient threshold that depends only on N and lower positive coordinate bound cannot have n=o(1/η) along this sequence even for N=4. Combined with theorem A, the order Θ(1/η) at fixed N=4 is sharp. No θ(log N) dimension lower bound claimed.

Proof for k=2: exact formula P_v(Y_n=2)=∑_{i<j}(v_i+v_j)^n−3∑_i v_i^n. Pair sum of two common labels and pair sum of two rare labels identical under p,q. Four mixed sums under p all 1/2; under q are 1/2+3t,1/2+t,1/2−t,1/2−3t. Common singleton sum under p is 2(1/2−2t)^n; q gives (1/2)^n+(1/2−4t)^n; rare singleton terms vanish after normalization by (1/2)^n as n→∞. Using (1+x/n)^n→e^x,
lim Δ_2/(1/2)^n = 4−2cosh(6c)−2cosh(2c)+3(1−e^(−4c))².
For c=.01, cosh x−1≤x²cosh(x)/2 by Taylor integral or power series; cosh(.06)≤1/(1−.06²)<1.01. Thus first three terms total ≥−40c²*1.01=−40.4c². Also 1−e^(−4c)≥4c−8c² by Taylor, so positive term ≥3c²(4−8c)²=46.0992c². Strict limit positive.

For k=3: the two common labels both appear with probability→1, by union bound of their absence, their probabilities→1/2. Exactly one of two rare labels appears with probability (1−r_1)^n+(1−r_2)^n−2(1−r_1−r_2)^n. The p−q difference tends to 2e^(−2c)−e^(−3c)−e^(−c)<0 strictly by strict convexity of exponential; replacing exactly-one-rare event by Y_n=3 changes probability by at most probability a common is absent, →0. Thus Δ_2>0 forces c_threshold<2 and Δ_3<0 forces c_threshold≥3, contradiction. For fixed min η only, bound n=Ω(1/η) necessary in worst case (sequence of explicit η values). All computations are open source pure math; no ecology real data claim.

## Exact independent finite controls
Executed V8 BigInt: weighted subset-power Möbius inversion computes each exact PMF, independent raw word recursion for small n. Relative to theorem's analytic proof (integral/union), this is a separate finite counting method. 283 single transfers and 363 multi-transfer cases, N≤9 and draw count≤286, at three successive/extended draw counts satisfying exact integer threshold; 11,661 pointwise inequalities strict, 166 small direct word vs inversion PMFs exact. Sharp family n=5,10,20,50,100,200,500,1000,2000 at t=1/(100n), all signs at k=0..4: 0-+-+. Small direct word check for n=5. Sampling is a deterministic test set, not proof or exhaustive of all real probability vectors.

Actual executed source (new Function(src)() in V8; can wrap in JS function):
```javascript
function pmf(a,n){let N=a.length,m=1<<N,v=Array(m).fill(0n),sum=a.reduce((s,x)=>s+x,0);for(let s=0;s<m;s++){let w=0;for(let j=0;j<N;j++)if(s>>j&1)w+=a[j];v[s]=BigInt(w)**BigInt(n)}for(let i=0;i<N;i++)for(let s=0;s<m;s++)if(s>>i&1)v[s]-=v[s^(1<<i)];let out=Array(N+1).fill(0n);for(let s=0;s<m;s++)out[s.toString(2).replaceAll('0','').length]+=v[s];if(out.some(x=>x<0n)||out.reduce((s,x)=>s+x,0n)!==BigInt(sum)**BigInt(n))throw Error('pmf');return out;}
function direct(a,n){let out=Array(a.length+1).fill(0n);function rec(k,s,w){if(k===n){out[s.toString(2).replaceAll('0','').length]+=w;return}for(let j=0;j<a.length;j++)rec(k+1,s|1<<j,w*BigInt(a[j]))}rec(0,0,1n);return out}
function assert(x){if(!x)throw Error('assert')}
function diff(p,q,n){let a=pmf(p,n),b=pmf(q,n);return a.map((v,i)=>v-b[i])}
function signs(d){return d.map(x=>x>0n?'+':x<0n?'-':'0').join('')}
let seed=10101;function r(k){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor(seed/2**32*k)}
let pair=0,comp=0,ineq=0,directN=0,mixed=0,largestN=0,largestDraw=0;
for(let i=0;i<800;i++){let N=3+r(7),q=Array.from({length:N},()=>1+r(15)),p=q.slice(),steps=0;for(let h=0;h<(i%2?1:5);h++){let a=r(N),b=r(N);if(p[a]>p[b])[a,b]=[b,a];let t=Math.floor((p[b]-p[a])/2);if(t>0){let x=1+r(t);p[a]+=x;p[b]-=x;steps++}}if(!steps)continue;if(steps===1)pair++;else comp++;
let D=q.reduce((s,x)=>s+x,0),eta=Math.min(...q),M=N-2,m=0,base=BigInt(D-eta),den=BigInt(D);
while(BigInt(2*M)*base**BigInt(m)>=den**BigInt(m))m++;
for(let n of [m+2,m+3,m+12]){let d=diff(p,q,n);assert(d.slice(1,N).every(x=>x<0n)&&d[N]>0n);ineq+=N;largestN=Math.max(largestN,N);largestDraw=Math.max(largestDraw,n)}
if(i<100){let n=1+r(4);for(let a of [p,q]){assert(direct(a,n).every((x,j)=>x===pmf(a,n)[j]));directN++}}
}
let sharp=[];for(let n of [5,10,20,50,100,200,500,1000,2000]){let D=100*n,p=[D/2-2,D/2-2,2,2],q=[D/2,D/2-4,3,1],d=diff(p,q,n);sharp.push([n,signs(d)]);assert(d[2]>0n&&d[3]<0n);if(n===5)assert(d.every((x,i)=>x===direct(p,n)[i]-direct(q,n)[i]));}
return {pair,comp,ineq,directN,largestN,largestDraw,sharp};
```
Actual output:
```json
{
  "pair": 283,
  "comp": 363,
  "ineq": 11661,
  "directN": 166,
  "largestN": 9,
  "largestDraw": 286,
  "sharp": [
    [
      5,
      "0-+-+"
    ],
    [
      10,
      "0-+-+"
    ],
    [
      20,
      "0-+-+"
    ],
    [
      50,
      "0-+-+"
    ],
    [
      100,
      "0-+-+"
    ],
    [
      200,
      "0-+-+"
    ],
    [
      500,
      "0-+-+"
    ],
    [
      1000,
      "0-+-+"
    ],
    [
      2000,
      "0-+-+"
    ]
  ]
}
```
The exact finite controls described above are separate from the analytic statement; no machine proof of the full theorem is claimed. 
