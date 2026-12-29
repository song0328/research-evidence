# Equal-sum partitions: eventual sufficiency of the slack condition for polynomially growing k

## Scope and prior work

Ebrahem, Hoory and Kotlar, [An infinite family of counterexamples to a conjecture on distance magic labeling](https://arxiv.org/html/2401.00807v2), §7 (2024), ask whether the necessary slack condition is sufficient for any fixed number k of parts when n is large enough. Their 2026 sequel, [Solvable and unsolvable instances of the equal sum partition problem](https://arxiv.org/html/2605.06071v2), §4–5, proves sufficiency for fixed linear families with strengthened normalized slack and asks about growing k or sublinear part sizes. The following constructive theorem needs only original nonnegative slack and holds for k=o((n/log n)^(1/3)). It includes every fixed k eventually. The general problem at arbitrary sizes and k remains open; known counterexamples outside this range are not contradicted. Historical priority and external peer review not claimed.

## Theorem

Let n≥4, k≥2, positive sorted integer p_i summing to n, S=n(n+1)/(2k) integer. Let P_j=Σ_{i≤j}p_i and f(h)=h(2n−h+1)/2, δ_j=f(P_j)−jS≥0 for all proper j, δ_0=δ_k=0. Define H=(k−1)(floor(log₂n)+24), B=2nH. If 4k ceil(√B)≤n, an exact partition of [n] into groups of sizes p_i each summing S can be constructed deterministically in polynomial time in explicit n,k. A simpler sufficient inequality is n≥128 k²H. Thus all sequences k=o((n/log n)^(1/3)) satisfy the hypotheses for sufficiently large n.

### Exact boundary-window transfers

Select every δ_j<B, plus endpoints. At j, let w=ceil√δ_j and z=n−P_j. The initial upper/lower windows contain [z+1,z+w] and [z−w+1,z]. Replace the upper window with w values from their union reducing sum by δ_j, lower receives complement. Explicitly, write δ_j=qw+r, 0≤r<w; in the joint ordered list with indices 0..2w−1 choose indices w+i−q−1_{i<r}, i=0..w−1 (w=0 needs no action). They are valid increasing distinct indices, reducing the old upper total by exactly δ_j. All selected windows are disjoint: from δ1≥0, p_min≥S/n>(n/(2k)); widths ≤n/(4k). Simultaneous transfers make every selected prefix exactly jS.

For a segment between selected a<b, with s=P_b−P_a, unchanged core L=s−w_a−w_b, actual span A=s+w_a+w_b, its total is (b−a)S. At the upper boundary the replacement labels all lie above its core, with sum increase δ_a; lower boundary labels all lie below the core, with decrease δ_b. For w_a≤h≤s−w_b, actual top-h sum is EXACTLY f(P_a+h)−f(P_a)+δ_a. For a proper r-group subset take h_min=P_(a+r)−P_a; this lies in the interval since each adjacent width≤the adjacent group size. The actual top h_min sum equals rS+δ_(a+r). Any other r-group subset has cardinality h≥h_min; monotonicity gives the same lower bound. Thus all proper subset slacks are at least B in a nonsingleton segment: no loss from its two boundary exchanges. The segment core has L≥s/2≥p_min, span A≤3L and A≤n. Translate the labels by offset o so they lie in [1,A]; the target for group i becomes S−o p_i. Subset slack is unchanged by this translation.

### Reserve exact corrections in each segment

For a nonsingleton segment of m groups, let d be largest power of 2 ≤L/2, M=ceil(2A/d)≤24, t=floor(log₂L)+M, R=(m−1)t≤H. Choose a hub group and reserve t disjoint pairs for each other group, having differences 1,2,...,d (powers of two) and M extra d. All R pairs can be chosen greedily within the untouched interval: at least L/2 available starting values for any difference, at most 4(R−1) blocked by used labels. The width condition implies n≥32k²H, so L/2≥n/(4k)≥8kH and p_min>R; all groups have enough slots.

The subset sums of the differences cover every integer 0..D, D=2d−1+Md≥2A+1 (each successive difference at most one plus the preceding sum). Set midpoint c=floor(D/2); each nonhub reserves the sum of its pair lows plus c, and the hub reserves the complementary sum of all paired labels. These are actual positive sums because attainable midpoint orientations exist. Defer choosing orientations. Preserve original group sizes by removing t slots per nonhub and R hub slots, together with the 2R actual labels. For any group subset removing a total r assigned slots, the top-sum drops by at most A max(a,r)≤2AR, where a counts removed actual labels within the old top set: discard extra labels or append from the remaining set as needed. Since original segment slack≥B≥2AR and reserved sums positive, all residual top-sum inequalities still hold, and total equality follows by conservation.

### Fractional construction and exact rounding

For arbitrary residual labels V, group capacities q_i and target sums T_i, assume all subset top-sum inequalities and total equality. Consider the compact transportation polytope with source row sum 1, group capacities q_i and nonnegative variables. Its linear image in the group sum coordinates is compact convex. For any linear objective y, sorting groups in decreasing coefficient and allocating descending labels contiguously attains every corresponding prefix maximum. Summation by parts gives y·T≤this maximum from the subset conditions. Separation proves T is in the attainable convex image. An exact rational, polynomial-size linear program finds the fractional assignment.

Within each group order positive source masses by label and cut the mass into unit bins. The item-to-bin relation has a fractional perfect matching, hence an integral perfect matching by Hall. In each bin the assigned label lies between smallest/largest supported labels; consecutive supports are ordered (may touch), so total difference from the fractional target is an integer e with |e|≤A−1. For each nonhub take a subset of reserved pair differences summing c+e. Choose high endpoints there and low elsewhere; hub receives complementary labels. The group sum is now exact; the hub follows by conservation. Restore translated labels; singleton segments already had the exact sum. This is a deterministic construction polynomial in explicit n (not log n); subset inequalities were proved analytically and need not be enumerated. The simple inequality n≥128 k²H implies the rounded width condition, and k³log n=o(n) gives eventual sufficiency.

### Optional adaptive local condition

The same proof allows recursive selection of a small offending interior slack against local threshold 2A(m−1)(floor(log₂A)+24). Insert a cut only if its width satisfies both adjacent size guards; recurse and check final actual reservoir capacity. All certified leaves are exact by the same lemmas. This is a sufficient algorithm, not a decision procedure for instances failing its guards.

## Independent finite checks

Two separate independent controls on 430080 actual labels, k=25 and 40, gave 20 physical boundary transfers, 422796 exact top-h identities, 22 leaves, 172 proper subset/shifted residual checks and 865 disjoint correction pairs. These controls check the new load-bearing local structure, not an end-to-end LP/rounding execution. The full exact existence/constructive proof is above.

```js

function audit(){
const A=(b,m)=>{if(!b)throw Error(m)},S=a=>a.reduce((x,y)=>x+y,0);
let result={labels:0,cutWindows:0,middleIdentities:0,leaves:0,subsets:0,pairs:0,fixtures:[]};
for(const [n,k,desired] of [[102400,25,[1,2,5,8,11,14,17,20,23]],[327680,40,[1,3,7,11,15,19,23,27,31,35,39]]]){
 const target=n*(n+1)/(2*k),f=h=>h*(2*n-h+1)/2;A(Number.isInteger(target),"integer");
 let P=Array(k+1).fill(0);P[k]=n;for(let j of desired){let x=0,y=n;while(x<y){let m=Math.floor((x+y)/2);if(f(m)>=j*target)y=m;else x=m+1}P[j]=x;}
 let C=[0,...desired,k];
 for(let z=0;z<C.length-1;z++){let a=C[z],b=C[z+1],q=Math.floor((P[b]-P[a])/(b-a)),r=(P[b]-P[a])%(b-a);for(let j=a+1;j<b;j++)P[j]=P[j-1]+q+(j>b-r?1:0);}
 let p=P.slice(1).map((x,i)=>x-P[i]),delta=P.map((x,j)=>f(x)-j*target),w=j=>Math.ceil(Math.sqrt(delta[j]));A(p.every((v,i)=>i===0||v>=p[i-1])&&delta.every(v=>v>=0),"valid");
 let cuts=[0],hist=[];function split(a,b){if(b-a<=1){cuts.push(b);return}let L=P[b]-P[a]-w(a)-w(b),range=P[b]-P[a]+w(a)+w(b),B=2*range*(b-a-1)*(Math.floor(Math.log2(range))+24);
 let inner=Array.from({length:b-a-1},(_,i)=>a+1+i).filter(j=>delta[j]<B).sort((i,j)=>delta[i]-delta[j]||i-j);if(!inner.length){cuts.push(b);return;}
 let j=inner[0];A(2*w(j)<=Math.min(p[j-1],p[j]),"cut guard");hist.push(j);split(a,j);split(j,b);}
 split(0,k);let bands=cuts.slice(1).map((b,z)=>Array.from({length:P[b]-P[cuts[z]]},(_,i)=>n-P[cuts[z]]-i));
 for(let z=1;z<cuts.length-1;z++){let c=cuts[z],l=w(c),d=delta[c];if(!l)continue;let x=bands[z-1],y=bands[z],hi=x.splice(x.length-l,l),lo=y.splice(0,l),combined=[...hi,...lo].sort((i,j)=>i-j),q=Math.floor(d/l),r=d%l,T=new Set(Array.from({length:l},(_,j)=>l+j-q-(j<r?1:0))),nx=combined.filter((_,j)=>T.has(j)),ny=combined.filter((_,j)=>!T.has(j));A(S(hi)-S(nx)===d&&S(ny)-S(lo)===d,"cut");x.push(...nx);y.unshift(...ny);result.cutWindows++;}
 A(new Set(bands.flat()).size===n,"labels");result.labels+=n;
 let info=[];
 for(let z=0;z<bands.length;z++){let a=cuts[z],b=cuts[z+1],m=b-a,V=bands[z].sort((x,y)=>y-x),N=V.length,pref=[0];for(let v of V)pref.push(pref.at(-1)+v);A(pref.at(-1)===m*target,"segment");result.leaves++;
 for(let h=w(a);h<=N-w(b);h++){A(pref[h]===f(P[a]+h)-f(P[a])+delta[a],"exact identity");result.middleIdentities++;}
 if(m===1)continue;let offset=n-P[b]-w(b),span=N+w(a)+w(b),L=N-w(a)-w(b),d=2**Math.floor(Math.log2(L/2)),D=[],M=Math.ceil(2*span/d);for(let x=1;x<=d;x*=2)D.push(x);for(let i=0;i<M;i++)D.push(d);
 let R=(m-1)*D.length,low=w(b)*2+1,high=span-2*w(a),Vnew=V.map(x=>x-offset),W=new Set(Vnew),used=new Set(),mid=Math.floor(S(D)/2),bs=Array(m).fill(0),rs=Array(m).fill(D.length);rs[0]=R;
 A(span<=3*L&&M<=24&&mid>=span-1&&L/2>4*(R-1),"capacity");
 for(let i=1;i<m;i++)for(let d of D){let x=high-d;while(used.has(x)||used.has(x+d))x--;A(x>=low&&W.has(x)&&W.has(x+d),"physical");used.add(x);used.add(x+d);bs[i]+=x;result.pairs++}for(let i=1;i<m;i++)bs[i]+=mid;bs[0]=S([...used])-S(bs);
 let rest=Vnew.filter(x=>!used.has(x)),rr=[0];for(let x of rest)rr.push(rr.at(-1)+x);
 for(let mask=1;mask<(1<<m)-1;mask++){let h=0,c=0,rh=0,T=0;for(let i=0;i<m;i++)if(mask>>i&1){h+=p[a+i];c++;rh+=p[a+i]-rs[i];T+=target-offset*p[a+i]-bs[i]}A(pref[h]-c*target>=delta[a+c]&&rr[rh]>=T,"subset and shifted residual");result.subsets++;}
 info.push({a,b,span,L,R});}
 result.fixtures.push({n,k,actualCuts:cuts,info});
}
return result;}

console.log(audit());
```
