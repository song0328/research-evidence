# Exact-size adaptive OR lower: three neighboring cardinalities and tilted posterior smoothing

This is a separate strengthening of frozen size-band proof the hard-prior construction reproduced in Appendix A. Primary target Bshouty et al. ALT2018 https://proceedings.mlr.press/v83/bshouty18a/bshouty18a.pdf §5 Q1; closest exact SWAT2020 https://doi.org/10.4230/LIPIcs.SWAT.2020.18 Theorems4/5/7 and Appendix10, exact count upper d log(d/δ) vs confidence lower, additive d log d gap. Previous prior search across latest group testing / archives in frozen note, no equivalent exact-size smoothing result found, not firstness. Darroch 1964, On the Distribution of the Number of Successes in Independent Trials, Ann. Math. Stat.35:1317–1321, Theorem4, https://doi.org/10.1214/aoms/1177703287 states mode within1 of mean (cross-check Pitman JCTA1997 https://www.stat.berkeley.edu/~pitman/453.pdf §2). Classical logconcavity, exponential tilting, Fourier bounds credited; new combination uniform posterior likelihood comparison and exact-size entropy transfer. Exact SWAT confidence distinctions remain credited; no new claim Q2 open. This proof is for FULL arbitrary adaptive OR, not mapped/sketch restricted, expected under exact d even if algorithm told 3 possible sizes but not which.

## 1. Main theorem pointwise and minimax scopes

Let integer d>=24, n>=8d, 0<ε<=1/16,0<δ<=1/3, u=max(1,εd), L=ln(1/δ), A=ε^-2 L. For any globally correct randomized adaptive OR estimator:
NEW lower on average over UNIFORM EXACT d-subsets, expected over internal seed,
Ω(d [ln min(n/d, d min(L,u)/u²)−C]_+)
for absolute constants; combines prior exact-size precision lower Ω(min(d,A)) all confidence and negative-union confidence lower Ω(min(d ln(n/d),(d/u)L)) if L>=20u. Therefore in precision-dominated d<=A, pointwise exact d worst AND uniform-average expected lower matches globally unknown-d constructive upper:
- L<=u: Θ(min{d ln(en/d), d ln(e+dL/u²)});
- L>=u: Θ(min{d ln(en/d), d ln(ed/u)+(d/u)L}).
Upper frozen occupancy variance interpolation + exact splitter. In particular exact count with constant δ (take ε<1/(4d) for any globally exact algorithm) Θ(d ln min(n/d,d)) for n>=8d, uniform average lower, including d log d when n>=d². This closes SWAT2020 exact constant-confidence additive gap on exact d if audited; no claim firstness. For d>A, previous exact precision lower Ω(A) matches *pointwise inf over globally valid algorithms* via favored-d pilot/dovetailed exact fallback from frozen scale note, which chooses favored d but remains correct all sizes. A single globally unknown-d upper has additional scale overhead, not pointwise additive necessity. No claim uniform global simultaneously O(A) at all d.

Proof new lower has two distinct likelihood lemmas: constant confidence smoothing (strong ≥1.8 ratio) and small failure probability extension (weaker exponentially decaying ratio). Present separately to audit.

## 2. Uniform two-neighbor smoothing for Poisson-binomial law (constant confidence)

Let p(j) pmf of sum of independent Bernoulli variables, may include deterministic zero/one components (translate by deterministic sum; support contiguous integer interval). Let mean μ, variance v=σ². Integer h>=1. For all integers j,
if v >= (160h)^2 then p(j−h)+p(j+h) >= (9/5) p(j).
If p(j)=0 trivial. Positive variance means some nondeterministic terms; all tilts preserve support, variance may change but bounded as below. This probability ratio lower holds even in far tails, critical because posterior r not near posterior mean.

### Fourier and Darroch central estimates
Log-concavity/no gaps of PB pmf follows from repeated Bernoulli convolution (standard, prior occupancy note provides explicit quadratic difference). Thus right-step ratio p(j+h)/p(j) nonincreasing over j where both positive, left-step nondecreasing. Mode m differs from mean by <1 (Darroch Theorem4 cited); floor/ceil μ are either mode or at distance1 from a mode, if μ integer it is mode.
Characteristic function modulus <=exp(−2v sin²(t/2)), standard product bound. Fourier inversion, sin(|t|/2)>=|t|/π on [−π,π], gives max p <=sqrtπ/(2sqrt(2v)) <=1/σ, also for deterministic shift. For ANY integers j and h (out-of-support masses0),
|p(j+h)−p(j)| <= |h|/(2π) ∫_R |t|exp(−2v t²/π²)dt = π|h|/(4v).
For σ>=1, Chebyshev puts >=3/4 mass within ±2σ of mean, at most4σ+1 integers, so max atom >=3/(20σ). At j0=floor or ceil mean, by Darroch and Fourier diff for distance<=1,
p(j0)>=3/(20σ)−π/(4σ²)>=1/(10σ) for σ>=16. If σ>=80h then p(j0±h)/p(j0)>=1− (πh)/(0.4σ) >=.9 (indeed .9018). These statements imply j0±h inside support in this variance regime, no divide-by-zero boundary.

### Exponential tilt converts arbitrary r to central or monotone tail
Pθ has pmf pθ(j)=exp(θj−ψ(θ))p(j); PB stays independent with p_iθ=e^θ p_i/(1−p_i+e^θ p_i), deterministic unchanged; mean μθ=ψ'(θ), variance vθ=ψ''(θ). For |θ|<=1, each variance ratio within [e^-1,e], so vθ between v/e and e v, μθ continuous increasing if v>0. Let θ_h=1/h<=1. If j between μ_{−θ_h} and μ_{θ_h}, choose |θ|<=θ_h with μθ=j. Then σθ>=σ/√e>=97h>80h, central both ratios≥.9; undo tilt:
p(j−h)+p(j+h) >= .9(e^{θh}+e^{−θh})p(j)>=1.8 p(j).
If j<μ_{−θ_h}, choose θ=−θ_h, j<=floor μθ. Log-concavity directional ratio at j ≥ ratio at j0=floor μθ, which is≥.9 by central estimate. All involved support exists because p(j)>0 and j+h<=j0+h inside support, so p(j+h)/p(j)>=.9 e >1.8. If above upper mean, symmetric left ratio using ceil. Clamp equality may use either case. Endpoint support boundaries handled by monotonic direction toward center, no p outside division. This proves uniform lemma.

## 3. Distinct confidence extension: weaker ratio down to v>=512h

For all integers j and h>=1, if v>=512h then
p(j−h)+p(j+h) >= (1/16) exp(−128 h²/v) p(j).
Again p(j)=0 trivial. Prove independently of constant-confidence lemma (except standard atom/mode/logconcavity).
First a central comparison for distribution Q (some tilt of P) with variance w>= (512/e)h and integer j0 equal floor or ceil its mean. For target z=j0±h, distance to mean <=h+1<=2h. Under an additional tilt τ with sign toward z, derivative variance≥w/e on [-1,1]; hence can attain exact mean z with |τ|<= e(h+1)/w <=2e h/w <1 (by continuity/monotonicity). Target in interior support guaranteed by attainable mean (variance positive) even at apparent endpoint. Tilted variance wτ<=e w and >=w/e>1. Since mean z integer Darroch mode at z, pτ(z)>=3/(20 sqrt(wτ))>=.15/(sqrt(e w)); original q(j0)<=1/sqrt w by Fourier. Reverse tilt at exact tilted mean:
q(z)=pτ(z) exp(ψ_Q(τ)−τ z) >=pτ(z) exp(−e w τ²/2),
since τμτ−ψ_Q(τ)=∫_0^τ t w_t dt <=e w τ²/2 also for negative τ (orientation). Thus q(j0±h)/q(j0) >=(.15/√e)exp(−2e³ h²/w) >=(1/16) exp(−2e³ h²/w). Denominator q(j0)>0 because floor/ceil mean inside contiguous support; no need lower atom there.

For original j, if between means at ±1, tilt to mean j, w>=v/e. Apply central comparison both ways then undo tilt: sum factor e^{θh}+e^{-θh}>=2. Outside mean range, clamp θ=−1 or +1, compare directional ratio via logconcavity to floor/ceil mean as §2, reverse factor e^h>=1. w>=v/e throughout; 2 e^4<128 yields asserted uniform ratio. This is a finite likelihood lower, not using upper tail bound backwards. No assumptions p_i<=1/2 needed, so applies posterior with deterministic confirmed bits, zero probabilities, etc.

## 4. Exact target cardinality chosen as prior mode

Use same hidden-base model as frozen size-band result: k blocks of m=floor(n/k) positions; each uniform independent base U_i, Xi iid Ber(.5), optional V_i uniform OTHER m−1 positions conditional U_i, if Xi1 include V_i. True count =k+X, X=ΣXi. Choose k,r integers for TARGET d=k+r with r central mode of Bin(k,.5):
d=3t: k=2t,r=t;
d=3t+1: k=2t+1,r=t;
d=3t+2: k=2t+1,r=t+1.
Then k>=16, k comparable d, r floor/ceil k/2. Set h=ceil(4εd)>=1. Since d<=(3k+1)/2, ε<=1/16, h<=ceil((3k+1)/8)<= (3k+9)/8 <=(k−1)/2 for k>=16, so r±h within [0,k]. All three priors supported in valid hidden sets. Success intervals for d and d±h disjoint: smaller neighbor gap (1−ε)d−(1+ε)(d−h)=(1+ε)h−2εd>0; larger gap (1−ε)(d+h)−(1+ε)d=(1−ε)h−2εd>0. Rounding h integral important. Exact-count algorithm also satisfies relative guarantee for any positive ε; choose e.g ε=1/(16d) to obtain exact-count lower u=1.

Draw UNCONDITIONAL product prior first, construct S and T as frozen proof. In S condition full bases, seed, lazy extra membership reveals for queries not hit by base; posterior Xi remain independent unresolved, confirmed bits deterministic; p_S(j)=P(X=j|S) PB with variance v(S) and support contiguous (possibly shifted). T is only actual+base OR pair, U_base union of pools with base OR0; h_i=remaining positions in block (different notation than neighbor h). Posterior variance v>=Σ_unresolved (h_i−1)/(4(m−1)). Actual Xi0 never confirmed. Estimator output function of S. All these posterior statements apply UNCONDITIONALLY, never condition Xi sum before factorization.

Now define conditional input laws P_j (X=j), with prior weight π_j=Pr(Bin(k,.5)=j). π_r is global mode mass, so π_{r±h}<=π_r. For any event E measurable in S,
P_j(E)=E[1_E p_S(j)]/π_j.
This is Bayes identity from unconditional posterior, not assuming product under P_j. It holds on finite terminal events even if some non-target inputs have nontermination; target expected finite assumed else lower trivial. If all expected finite standard, no issue.

## 5. Exact target low-variance probability through alternative errors

Let H_eff=min(L,h) (>=1 for δ<=1/3,h>=1). Take large threshold V0=10^6 h²/H_eff. Event E = estimator output lies in relative d-success interval AND v(S)>V0. This event under either alternative P_{r±h} necessarily wrong, so P_{r±h}(E)<=δ. By Bayes and πalt<=πr, if posterior ratio sum≥c on E,
2δ >=P_{r−h}(E)+P_{r+h}(E)
>= E[1_E(p_S(r−h)+p_S(r+h))]/π_r
>= c P_r(E).
No need success on posterior mean; uniform ratio applies any target r including tail or zero (if zero contributes nothing).

Case H_eff<=32: v>V0>=31250h²>(160h)² so §2 c=1.8. Then P_r(E)<= (10/9)δ, and actual success P_r≥1−δ implies P_r(v<=V0)>=1−(19/9)δ>=8/27=.296... .
Case H_eff>32: v>V0>=10^6 h so §3 applies, ratio≥(1/16)exp(−128 H_eff/10^6)≥exp(−H_eff/2) (since ln16< H_eff/4 and 128/10^6<1/4). Hence P_r(E)<=2δ exp(H_eff/2)<=2exp(−H_eff/2), negligible, and low-var probability≥1−δ−2e^(−H_eff/2)≥8/27. Thus for ALL confidence δ<=1/3, exact-target conditional law has constant probability v<=10^6 h²/min(L,h). This is pointwise transfer step replacing size-band unconditional anti-concentration.

## 6. Entropy under exact target, and uniform averaging

Under P_r, #actual zeros=k−r deterministic >=k/3. All zeros unresolved in S. On low-variance event, Σ_zero(h_i−1)/(m−1) <=4V0; at least k/6 zero blocks obey (h_i−1)/(m−1)<=24V0/k (pigeonhole), so h_i/m<=1/m+24*10^6 h²/(k min(L,h)). Then
Σ ln(m/h_i)>= (k/6) [ln min(m,k min(L,h)/h²)−ln(1+24*10^6)]_+.
This event P_r mass>=8/27. Now condition T entropy on exact X=r. Crucially base positions independent of X, so P(T|seed,X=r)<=∏h_i/m still, because any T forces every base outside U_base. Prefix-free extended paths charge at most2 bits per actual query; hence
2ln2 E_r Q>=E_r Σ ln(m/h_i) >=c k [ln min(m,k min(L,h)/h²)−C]_+.
S posterior independence was before conditioning, transferred by likelihood; T entropy conditional valid because bases independent of X, not S. With k≈d, m≈n/d, h≈u=max1,εd, min(L,h) comparable min(L,u), desired new lower. Prior exact-size precision/confidence bounds combine at same exact d (may use different hard distributions, but all uniform averaging as next paragraph).

Hard prior P_r structured exact size d, not uniform original label sets. To obtain UNIFORM-average lower for any arbitrary globally correct algorithm A, wrap it in independent uniform random permutation of n labels: simulate A on π(I) by translating every query back with π^-1. For every fixed I of size d, π(I) uniform exact d; expected cost wrapper equals average cost of A over uniform exact d. Correctness retained for all inputs including neighboring sizes; random permutation just part of seed. Apply structured lower to wrapper. Thus lower on uniform exact d average of A, not just existence, and prior precision/confidence average lower can combine. No extra queries.

For d<=A=ε^-2L, previous pointwise precision min(d,A) gives baseline Ωd absorbing additive log constant. If L<=u, combine with new log yields Ω(min{d ln(en/d),d ln(e+dL/u²)}). If L>=u, entropy yields Ω(min{d ln(en/d),d ln(ed/u)}); previous negative-union high confidence for L>=20u gives Ω(min{d ln(n/d),(d/u)L}); for u<=L<20u second term O(d) covered baseline. Max of capped terms comparable capped sum, giving high-confidence formula. Upper frozen globally correct interpolation. If d>A desired pointwise minimax ΩA, favored-d pilot with exact fallback gives O(A) while ensuring all-size correctness, but depends on favored d; no simultaneous global scale removal. 
This improves prior size-band theorem to pointwise and uniform average; exact SWAT20 d log d gap now closes for constant δ under exact size in large universe. n>=8d and d>=24 state; no claim edge cases near n where approximate intervals may allow zero-query fixed guess for heavily biased target.

## 7. Fresh exact controls

n12,k4,m3,r2,h1, five new adaptive query policies, all 20,736 latent assignments each. Direct true oracle vs lazy simulator 606,336 outcomes/103,680 input-policy runs. 1140 enhanced leaves,5700 exact posterior pmf coefficients via independent product polynomial (confirmed bit factor z, unresolved [m−1,|B_i|]) compared to enumerated counts, includes 28 zero-center mass leaves (ratio trivial). 273 exact conditional T support count inequalities under fixed j∈{1,2,3},15 entropy comparisons. 60 conditional-event Bayes reweighting comparisons using posterior polynomial vs direct counts. Independent large-variance binomial p=.5 exact adjacent ratio controls N131072 and262144, every center including endpoints:393218 integer comparisons, min ratio sum1.99996948≥1.8, both v>=160². Proof uniform arbitrary PB via analytic tilting/Darroch, not inferred from binomial tests. 
Negative controls: prior mode πalt<=πr needed for clean Bayes bound (can generalize with ratios but not assume); p_S(r)=0 contributes zero; posterior conditional on exact r is NOT independent and no such assumption made. If deterministic confirmed terms, mean/mode shifts; Fourier modulus unchanged. If j outside support lemma trivial; if clamp direction toward center support guaranteed by central ratio. If h exceeds half base count alternatives invalid, hence explicit epsilon and d range. T pairs only charged 2 bits, not richer S. No physical experiments or sensitive input data.

Replay:
```js
function assert(x){if(!x)throw Error("FAIL")}function pc(x){let a=0;for(;x;x&=x-1)a++;return a}
let k=4,m=3,n=12,r=2,h=1,M=m*(m-1)*2,TOT=M**k,block=Array.from({length:k},(_,i)=>((1<<m)-1)<<(i*m));let all=Array(k+1).fill(0);let inputRuns=0,orChecks=0,leaves=0,bayesChecks=0,supportChecks=0,entropyChecks=0,events=0,endpointChecks=0;
for(let policy=0;policy<5;policy++){let Smap=new Map(),Tmap=new Map(),qsum=Array(k+1).fill(0),tot=Array(k+1).fill(0);
for(let z=0;z<TOT;z++){let v=z,U=[],V=[],x=0,base=0,I=0;for(let i=0;i<k;i++){let s=v%M;v=Math.floor(v/M);let a=Math.floor(s/(2*(m-1))),on=Math.floor(s/(m-1))%2,b=s%(m-1);if(b>=a)b++;a+=i*m;b+=i*m;U.push(a);V.push(b);base|=1<<a;I|=(1<<a)|(on?1<<b:0);if(on)x|=1<<i}
let j=pc(x);tot[j]++;let T="",S=U.join(",")+"|",UB=0,prev=0,steps=0,cand=block.map((b,i)=>b&~(1<<U[i])),confirmed=0;while(steps<4+policy){let Q=0;for(let i=0;i<n;i++)if(((i+3)*(steps+2)+7*prev+11*policy)%19<(5+steps*3)%17+1)Q|=1<<i;steps++;let b=!!(Q&base),yes=b;T+=Number(b);if(!b){UB|=Q;for(let i=0;i<k;i++){let hit=!!((x>>i&1)&&(Q>>V[i]&1));S+=i+":"+(Q&block[i])+":"+Number(hit)+";";if(hit){confirmed|=1<<i;cand[i]&=Q;yes=true;break}else cand[i]&=~Q}}T+=Number(yes);S+="|";assert(yes===!!(Q&I));orChecks++;prev=2*prev+Number(yes);if(T.endsWith("0000"))break}
let a=Tmap.get(T)||{counts:Array(k+1).fill(0),h: block.map(b=>pc(b&~UB))};a.counts[j]++;Tmap.set(T,a);let b=Smap.get(S)||{counts:Array(k+1).fill(0),T,steps,cand,confirmed};assert(b.T===T&&b.steps===steps&&b.cand.join(",")===cand.join(",")&&b.confirmed===confirmed);b.counts[j]++;Smap.set(S,b);qsum[j]+=steps;inputRuns++}
for(let j=0;j<=k;j++)assert(tot[j]>0);for(let a of Tmap.values())for(let j of [r-h,r,r+h]){assert(a.counts[j]*m**k<=tot[j]*a.h.reduce((s,v)=>s*v,1));supportChecks++}
for(let j of [r-h,r,r+h]){let H=0,LB=0;for(let a of Tmap.values())if(a.counts[j]){H+=a.counts[j]/tot[j]*Math.log(tot[j]/a.counts[j]);LB+=a.counts[j]/tot[j]*a.h.reduce((s,v)=>s+Math.log(m/v),0)}assert(H+1e-9>=LB&&H<=2*Math.LN2*qsum[j]/tot[j]+1e-9);entropyChecks++}
for(let [s,b] of Smap){let total=b.counts.reduce((a,c)=>a+c,0);let w=[1];for(let i=0;i<k;i++){let c=pc(b.cand[i]),p0=b.confirmed>>i&1?0:m-1,p1=b.confirmed>>i&1?1:c;let nw=Array(w.length+1).fill(0);for(let a=0;a<w.length;a++){nw[a]+=p0*w[a];nw[a+1]+=p1*w[a]}w=nw}let W=w.reduce((s,z)=>s+z,0);for(let j=0;j<=k;j++){assert(b.counts[j]*W===total*w[j]);bayesChecks++}if(!b.counts[r])endpointChecks++;leaves++}
for(let pred of [b=>b.steps>=3,b=>b.T.endsWith("11"),b=>b.counts[r]>0,b=>b.T.includes("01")]){let a=Array(k+1).fill(0),sum=0;for(let b of Smap.values())if(pred(b)){for(let j=0;j<=k;j++)a[j]+=b.counts[j];sum+=b.counts.reduce((a,c)=>a+c,0)}for(let j of [r-h,r,r+h]){let left=a[j]/tot[j],right=0;for(let b of Smap.values())if(pred(b)){let w=[1];for(let i=0;i<k;i++){let c=pc(b.cand[i]),p0=b.confirmed>>i&1?0:m-1,p1=b.confirmed>>i&1?1:c;let nw=Array(w.length+1).fill(0);for(let a=0;a<w.length;a++){nw[a]+=p0*w[a];nw[a+1]+=p1*w[a]}w=nw}right+=b.counts.reduce((s,c)=>s+c,0)/tot[j]*w[j]/w.reduce((s,c)=>s+c,0)}assert(Math.abs(left-right)<1e-10);events++}}
}
let ratios=0,minRat=Infinity;for(let N of [131072,262144]){for(let r=0;r<=N;r++){let num=BigInt(N-r)*BigInt(N-r+1)+BigInt(r)*BigInt(r+1),den=BigInt(r+1)*BigInt(N-r+1);assert(5n*num>=9n*den);minRat=Math.min(minRat,Number(num)/Number(den));ratios++}}text({inputRuns,orChecks,leaves,bayesChecks,supportChecks,entropyChecks,events,endpointChecks,ratios,minRat})
```


## Appendix A. Complete hard-prior and two-transcript construction
## 2. Hard prior: each block one hidden base and independent optional extra

Partition km items into k blocks size m, remaining n−km always nondefective. Give partition to algorithm if desired. In block i choose base U_i uniformly among m positions, independent across blocks. Xi iid Bernoulli(1/2), extra V_i uniformly among OTHER m−1 positions conditional U_i, independent across blocks and of Xi. Actual defective set I consists U_i and V_i when Xi=1. No duplicates, d=k+ΣXi exactly, in [k,2k]. Extra positions live in same block as base, not known separate domains (the latter would invalidate lower). All original queries arbitrary subsets of all items, may cross blocks freely. Fix independent internal seed r; actual algorithm deterministic given OR answers. Assume finite worst-input expected or bound trivial; finite hard support => almost surely all runs halt for a.e. seed.

## 3. Two DIFFERENT transcripts, their roles not interchangeable

T = extended answer path containing pair (actual OR answer, base-only OR on SAME query) for each actual query, plus stopping. Base-only bit is hypothetical analyst record, not given algorithm. At most 2 bits per actual query (only 3 possible pairs). Given seed and T, sequence of actual queries determined (algorithm uses actual answers only). Define U_base = union of all query pools for which base-only OR=0, even when actual OR=1 from extras. For block i let h_i=|block_i\U_base|≥1 as true U_i never in union. For any fixed seed and path T, all bases must lie in respective complements; independent uniform bases imply
P(T|r) <= ∏_i (h_i/m)
(irrespective of extra constraints). Thus self-information −ln P(T|r) ≥Σ ln(m/h_i). The same bound holds conditional on event C depending only on Xi (independent of bases). Prefix-free stopping paths for fixed seed (actual algorithm halts deterministically on actual answers, so no extended terminal path prefix of another), Kraft/Shannon gives H(T|r)≤2ln2 E[Q|r], also conditional on C. Hence
2ln2 E[Q|C] ≥ E[Σ ln(m/h_i)|C].
Only original OR plus one hypothetical bit is charged; do NOT charge the stronger postprocessing transcript below, which may reveal much more.

S = different stronger transcript for posterior analysis, including full base positions U and seed r, plus lazy individual extra membership responses. Construct exact simulator given all bases: for actual query Q, if any base in Q return1 without inspecting extras. Otherwise scan blocks in deterministic order, testing event (Xi=1 and V_i in Q∩block_i), stop at first positive or exhaustion. Return exact OR. Actual query path depends only on original OR outcomes; simulator chooses extra tests using full bases and already exposed extra outcomes. Conditional on full bases, initial extra states (Xi,V_i) independent across blocks. Each local revealed event constrains only one state's possibilities; chosen next tests/stopping deterministic from prior prefix; induction gives posterior product across blocks after any terminal S. No unseen constraints from actual OR because all answers computed exactly. Confirmed positive extra block Xi known1 (position may remain unknown). In every unresolved block, all extra tests so far negative. Let B_i allowed extra positions if Xi=1, m−1 original possibilities, excluding union of pools actually checked for that block. Bayes formula
π_i=P(Xi=1|S)=|B_i|/(m−1+|B_i|)<=1/2.
Xi=0 blocks never confirmed. Every pool inspected for extra had base OR0; thus B_i contains (block_i\U_base) minus true U_i, |B_i|≥h_i−1. Posterior distribution of X=ΣXi is deterministic confirmed contribution + independent Bernoulli unresolved indicators, with conditional variance
v(S)=Σ_unresolved π_i(1−π_i)≥Σ_unresolved (h_i−1)/(4(m−1)).
Actual estimate is function of S, because S simulates all original answers/stop. This is NOT a claim of posterior independence conditional on original OR or T; only S. T is function of S (bases known, extra answers determine actual run). No cost/entropy upper for S needed.


## Appendix B. Complete matching unknown-size upper construction
## Result A. Smooth upper

For actual unknown d≥1, ε∈(0,1/16],δ∈(0,1/3], u=max(1,εd), L=ln(1/δ), a randomized adaptive OR estimator correct for all hidden sets has expected queries
O(min{d ln(en/d), ln(2+ln d)+ε^-2 L, d ln(e+(d/u)(exp(C L/u)−1))})
for absolute C (large, not optimized). In particular if L<=u and εd>=1, third term simplifies to O(d ln(e+ε^-2 L/d)); for L>=u recovers O(d ln(ed/u)+(d/u)L). Generic precision upper and high-confidence tolerant hash prior own frozen notes; here new smooth intermediate upper. If δ fixed, n≥d³, ε=(d ln d)^−1/2, A=ε^-2 L≈d ln d, generic and tolerant upper both O(d ln d) while this gives O(d ln ln d), strict rate improvement. Prior universal lower Ω(min(d,A)) only Ω(d) there, so remaining loglog gap open. Near d≈A matching order already from generic upper; do not count same as novel closure. No claim all moderate optimality.

## A1. Exact occupancy and martingale variance

Hash d fixed defectives independently uniformly to B labels, K_i distinct occupied after i arrivals, K=K_d. a=1−1/B, μ(x)=B(1−a^x). E K=μ(d). Given first i placements, expected final count Z_i=B−(B−K_i)a^{d−i}; Z_0=μ(d), Z_d=K. Let Y_i=K_i−K_{i−1}∈{0,1}, p_i=1−K_{i−1}/B. Then Z_i−Z_{i−1}=a^{d−i}(Y_i−p_i), conditional mean0, absolute<=1, conditional variance a^{2(d−i)}p_i(1−p_i) <=(i−1)/B. Sum deterministic bound V=d(d−1)/(2B)≤d²/(2B). This is smaller than generic bounded differences variance ~d when B>>d; no assumption independent occupied indicators.

Derive Bennett tail self-contained: for |y|<=1, θ>=0, e^{θy}<=1+θy+y²(e^θ−1−θ) (power series each higher term <=y²). Thus conditional mgf of increment ≤exp(v_i(e^θ−1−θ)), with deterministic v_i=(i−1)/B. Iterate conditional expectations, apply Chernoff optimize θ=ln(1+t/V), also to negative increments. For larger V=d²/(2B)>0 (safe d1), Pr(|K−μ(d)|>=t)≤2 exp(−V h(t/V)), h(z)=(1+z)ln(1+z)−z. h(z)≥(z/2)ln(1+z): derivative of difference =.5[ln(1+z)−z/(1+z)]≥0. Hence tail ≤2 exp(−(t/2)ln(1+t/V)).

## A2. Unknown d, exact inversion and finite hash

Use previously verified nested median geometric levels, independent of subsequent hash, with failure budget δ/2. It returns D=2^{Jmed+3} where d≤D≤32d w.p.≥1−δ/2, expected scale cost O(log(2+log d)+L). Set t=max(1,εD)/256, L'=ln(4/δ), and choose B the smallest power of2 at least
max{8D, [D²/(2t)](exp(2L'/t)−1)}.
Then on good D, d≤D and V=d²/(2B)≤D²/(2B), so ln(1+t/V)≥2L'/t, tail ≤δ/2. If B>=n, bypass hash and exact-count original n items (cost cap); compare log B, not actually build giant universe. Else hash items via fair bits independently, count occupied bucket labels exactly using deterministic binary splitting on buckets (each OR over union of original fibers). Cost O(K ln(eB/K))≤O(d[1+ln_+(B/d)]), because K≤d and K≤B. Parent previous tolerant-hash note has independent splitter proof, no repetition here.

Invert μ: derivative μ'(x)=B(−ln a)a^x≥a^x≥a^{2D}≥1−2D/B≥3/4 on [0,2D], since 2D integer and B≥8D, Bernoulli inequality. Clip observed K to [μ(0),μ(2D)] (interval contains μ(d) on good D); solve μ(dhat)=clipped K, error ≤2|K−μ(d)|≤2t. For good D≤32d, t≤u/8, hence pre-round error≤u/4. If εd<=1, u=1, round exact d (error<.5). If εd>1, round adds .5 and total≤u/4+.5< u. Numerical approximation if desired has margin. Relative guarantee with union failure ≤δ. This counts occupied bins exactly, corrects expected collision loss rather than insisting it be small; statistical bias inversion prior linear counting, no novelty of transform.

## A3. Expected hash cost across bad coarse scales

Set R=max(1,d/D), S=max(1,D/d), v=max(1,εD), u=max(1,εd). By frozen geometric median tails P(Jmed>=jd+k)≤2^{2-k}, P(Jmed<jd−k)≤2e^{−2^k}; E R, E ln S, E ln R all O1. (Lower-tail double exponential outweighs 2^k.) Also D/v≤(d/u)S and v≥u/R. Since t=v/256, L'≈L (δ<=1/3), rounded B implies
1+ln_+(B/d) ≤ O(1)+ln S+ln[1+C0(d/u) S (exp(C1 (L/u)R)−1)].
For R>=1 and x>=0, exp(xR)−1=R∫_0^x exp(Ry)dy <=R exp(x(R−1))(exp x−1). Thus log bracket <=ln[1+C0(d/u)(exp(C1 L/u)−1)]+ln S+ln R+C1 (L/u)(R−1). Take expectation: extra O(1+L/u), dominated by baseline log(e+(d/u)(exp(C L/u)−1)), since d/u>=1. Coarse scale cost also dominated by d times this log. For L<=u, exp(C L/u)−1<=C' L/u (constant though huge); gives d ln(e+dL/u²). For L>=u, log bound O(ln(ed/u)+L/u). 
Dovetail this estimator with deterministic original splitter (exact) and generic precision estimator from previous note, using failure δ/2 budgets per approximate. Stop first finishes; union bound correct; expected cost ≤constant min of individual expected costs, so huge L or giant B cannot hurt. Dovetail standard Ron–Tsur prior. Actual algorithm knows only n, ε, δ; does not need to choose branch by actual unknown d.


The nested geometric median and exact splitter details are provided in the independently checked high-confidence record https://github.com/song0328/research-evidence/blob/aacf2b2a22d33e7fef5abddf74243a2dea87b29f/checks/alt18-high-confidence-tolerant-hash-coverage.md. The earlier fixed-cardinality precision lower is independently preserved https://github.com/song0328/research-evidence/blob/8fb0dba4ea92dcbbe3b05be20cb2721fe4474885/checks/alt18-adaptive-group-testing-precision-confidence.md. 

## Independent verification, 2026-12-24 19:36 KST
Audited the pointwise proof and underlying occupancy bound, rather than relying on size-band extrapolation. Darroch's mode/mean theorem (1964 Thm4, independently checked Pitman JCTA1997) yields the floor/ceil mean one-step atom bound. The Fourier Gaussian comparison and adjacent difference constants are valid; variance under |θ|≤1 scales by e^±1. Tilt at small h^-1 forces central ratio or monotone tail via log concavity, and the second tilt at target integer gives the weak exp(-128 h²/v)/16 lower with v≥512h. Deterministic shift and support endpoints handled explicitly; reverse KL integral orientation for negative τ is positive and bounded. For d=3t,3t+1,3t+2 the exact r target is a binomial mode; both neighbor sizes exist and intervals disjoint at ε≤1/16,d≥24. No conditional-product mistake: S is a separate full-base and optional weak-membership path under the unconditional product prior; an event and terminal output are S-measurable. Low variance transferred under conditional exact X=r by Bayes, then T entropy conditional X=r because U independent of X. T paths are prefix-free given algorithm seed, extra witness transcript is never charged. Posterior variance bounds and deterministic zero count imply h_i small on a constant conditional probability event; symmetrization converts hard structured expected lower into uniform exact d lower for any globally correct algorithm. Previous exact-size uniform precision and high-confidence lower are combined at same exact d. On upper, conditional martingale variance d²/(2B), deterministic increment bounds, Bennett inequality, Lipschitz inversion on clipped [0,2D], rounding margins, finite hashing, bad-scale moment and dovetail guarantee all checked. Explicit source SWAT2020 introduction pp2, Theorem4/5, Theorem7 p8: exact-count additive d log d gap in their analysis; here exact order at fixed δ for d≥24,n≥8d, not two-size-known-d-only setting, asymptotic constants not sharp. Prior exact-count confidence method credited; current search found no identical result, no priority claim. No general loglog additivity for every d or dense boundary asserted.
Independent new controls: 331,776 input-policy paths including 175,111 early stops, 1,348,446 actual OR checks, 16,028 exact posterior polynomial and 16,028 separate Bayes coefficient checks, 1,672 conditional base support inequalities. Heterogeneous two-binomial convolution log ratios across four parameter sets: 234 weak bounds and 26 strong bounds at central, tails, and both endpoints; minimum strong ratio 1.99996224695; minimum weak log margin 3.46986851. Numeric controls not universal proof. Additional independently checked bound cases as above. Scoped new precise order over sparse pointwise precision-dominated region and fixed-confidence exact count, no claim all n, all-d simultaneous optimum or historical priority.
