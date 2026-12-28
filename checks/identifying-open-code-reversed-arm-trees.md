# Identifying open codes: a stronger tree family from reversed arm gluing

## Statement
For each fixed integer D≥4 and s≥2, there is a connected tree with maximum degree D on n=(4D−2)s+2 vertices whose minimum identifying open code has exactly n−2s vertices. Its limiting density is (2D−2)/(2D−1), exceeding the ratio (2D−3)/(2D−2) proposed as a construction target in Remark 15 of Chakraborty, Foucaud and Henning, [Identifying open codes in trees and 4-cycle-free graphs of given maximum degree](https://arxiv.org/html/2407.09692v2#S4). Their universal upper bound (2D−1)/(2D) remains strictly higher. No general tightness or historical priority is asserted.

An IOC S has a nonempty distinct open-neighborhood intersection N(v)∩S for every vertex v, including vertices of S.

## Construction and matching lower and upper bounds
Take s pairs of reduced subdivided stars. Each star has a center c, one short neighbor u, and D−1 length-two arms c–x_j–y_j. Join the two shorts in each pair (the finite pair ingredient is credited to the paper above, Section 4). Join consecutive pairs by identifying an unused arm in one with an unused arm in the next in opposite orientation: x_A=y_B and y_A=x_B. The two original arm edges become one edge, and the two centers are connected by a length-three path. Use the right star in one pair and the left star in the next, so no star uses more than one link. This is a tree, retains center degree D, and each gluing removes two vertices, giving the stated n.

For every star i, consider its center, its D−1 terminals and its partner's short. At most one vertex in this group can be outside an IOC: if the center is absent, every terminal is needed to dominate its support; if two terminals are absent, their supports have the same singleton intersection with the code. If the partner's short is absent, the star's own short requires the center and has the singleton intersection containing it; omitting any terminal would duplicate that intersection at its support. Each glued bridge vertex fills a terminal role in precisely one group, even though it serves as a support in the other star. The 2s groups are disjoint and all remaining vertices are unglued supports, which are forced by their terminal leaves. Thus at most 2s physical vertices can be omitted.

Select all vertices except the 2s shorts. Each short and ordinary terminal has a distinct singleton intersection; all remaining vertices have at least two selected neighbors. In a tree two distinct vertices cannot have two common neighbors, hence these intersections are distinct as well. This provides the matching upper bound n−2s and certifies open-twin-freedom.

## Independent computational supplement
The following independently constructed raw graph check verifies connectedness, exact order, maximum degree, explicit code and the lower bound from raw forbidden omissions (whole neighborhoods and symmetric differences). Singleton constraints force supports; the remaining pair constraints give exactly 2s disjoint cliques of size D+1. Twenty cases from D∈{4,5,7,10}, s∈{2,3,5,8,13} passed. This finite replay supplements the general argument rather than proving it by sampling.

```js
function check(D,s){
 const N=Array.from({length:4*s},()=>new Set);const link=(i,j)=>{N[i].add(j);N[j].add(i)};const newv=()=>{N.push(new Set);return N.length-1};
 const c=i=>2*i,u=i=>2*i+1;for(let i=0;i<2*s;i++)link(c(i),u(i));for(let i=0;i<s;i++)link(u(2*i),u(2*i+1));
 const remains=Array(2*s).fill(D-1);for(let i=0;i<s-1;i++){let a=newv(),b=newv();link(c(2*i+1),a);link(a,b);link(b,c(2*i+2));remains[2*i+1]--;remains[2*i+2]--}
 for(let i=0;i<2*s;i++)for(let j=0;j<remains[i];j++){let a=newv(),b=newv();link(c(i),a);link(a,b)}
 const n=N.length;const omitted=new Set(Array.from({length:2*s},(_,i)=>u(i)));
 const sig=N.map(a=>[...a].filter(x=>!omitted.has(x)).sort((x,y)=>x-y).join(','));
 const Q=[0],seen=new Set(Q);for(let k=0;k<Q.length;k++)for(const v of N[Q[k]])if(!seen.has(v)){seen.add(v);Q.push(v)}
 if(n!==(4*D-2)*s+2||seen.size!==n||N.reduce((a,b)=>a+b.size,0)!==2*(n-1)||Math.max(...N.map(a=>a.size))!==D||new Set(sig).size!==n||sig.includes(''))throw Error('upper');
 const F=[];for(let i=0;i<n;i++){F.push([...N[i]]);for(let j=0;j<i;j++)F.push([...N[i]].filter(x=>!N[j].has(x)).concat([...N[j]].filter(x=>!N[i].has(x))))}
 const forced=new Set(F.filter(a=>a.length===1).map(a=>a[0]));const C=Array.from({length:n},()=>new Set);for(let a of F)if(a.length===2&&!a.some(v=>forced.has(v))){C[a[0]].add(a[1]);C[a[1]].add(a[0])}
 const done=new Set(forced),sizes=[];for(let i=0;i<n;i++)if(!done.has(i)){const q=[i];done.add(i);for(let k=0;k<q.length;k++)for(let j of C[q[k]])if(!done.has(j)){done.add(j);q.push(j)}if(q.some(v=>C[v].size!==q.length-1))throw Error('not clique');sizes.push(q.length)}
 if(sizes.length!==2*s||sizes.some(v=>v!==D+1))throw Error('lower');
 return [D,s,n,n-sizes.length]
}
let out=[];for(let D of [4,5,7,10])for(let s of [2,3,5,8,13])out.push(check(D,s));console.log(JSON.stringify(out));
```

Examples: D=4, s=2 gives (n,γ)=(30,26); s=13 gives (184,158). For D=4 the limiting density is 6/7 rather than the open target 5/6. The construction does not establish that strong direct methods cannot prove the same result. The original paper's higher asymptotic upper-bound tightness question is still unresolved here; the prior-art comparison is limited to the cited primary paper and related search, not an assertion of firstness.
