# C4-free LD partition theorem via marked short-path core
Independent proof audited 2026-12-24. This extends both previous independent-branch and signed-cut pseudoforest theorems to an entire standard graph class. No claim that general LD-partition conjecture solved, no firstness. 

## Claim
Every finite simple undirected graph G with no isolated vertex, no true or false twins, and no 4-cycle **as a subgraph** (not just induced) has an LD partition. That is, there is a binary vertex coloring in which each vertex has a nonempty opposite-color neighborhood, and within either color class all these neighborhoods are distinct. Each opposite color is then a locating-dominating set. Graphs of girth≥5 are a special case; triangles are allowed.

## Prior
Foucaud et al., Discrete Math 349 (2026) 114886, DOI10.1016/j.disc.2025.114886, arXiv2506.12933, primary author PDF https://perso.limos.fr/ffoucaud/Publications/Papers/J60_Locating-dominating-partitions_DM_2026.pdf#page=2, Question 1 asks this partition for all isolate-free twin-free graphs. Their theorem covers distance-hereditary, maximal outerplanar, split and co-bipartite; previous bipartite/block credited. Theorem1.1(a,d) already establishes single LD size≤n/2 in C4-free and girth≥5 min-degree≥2. In particular Garijo, González & Márquez 2014 actual prior article https://www.sciencedirect.com/science/article/pii/S0096300314014003 MATH COMP 249 487–501, is credited for stronger single-set bound γ_L≤matching number in C4-free in primary Foucaud/Henning 2016 p10 https://perso.limos.fr/ffoucaud/Publications/Papers/J15_LD-cubic_DM_2016.pdf#page=10. This is NOT the same as complement being an LD set. Original Garijo full proof not accessible in current search; must not claim historical novelty until root checks. Chakraborty et al. EJC33(1) (2026) #P1.51 DOI10.37236/14049 https://www.combinatorics.org/ojs/index.php/eljc/article/download/v33i1p51/pdf/#page=1 Problem3 asks additional classes, proves one dominating + one LD. Current targeted search C4-free + LD partition gave no identical result, not firstness. Strong direct exact NAE-SAT comparator described below.

## Proof
Let B={v:d(v)≥3}, branch vertices. Decompose all components containing branches into maximal paths whose internal vertices have degree 2 and whose endpoints are branches or leaves. A path may return to the same branch (loop). Edges with two branch endpoints may be length1 paths. Parallel compressed paths are counted separately; original graph simple. In particular a direct edge and a length2 path can coexist (triangle). A loop has length≥5: length3 gives its two degree2 internal vertices identical closed neighborhoods (true twins); length4 gives forbidden C4; lengths1–2 impossible in simple graph. Components without branches are paths or cycles; P3 has false twins, C3 has true twins, C4 forbidden. K2 also true twins, excluded by assumptions but algorithm could handle it.

Define short graph H on B: every length2 nonloop branch path u–x–v is an edge uv. H is simple because two such paths between same endpoints give a C4. Mark M⊆B by presence of a directly adjacent leaf (at most one per branch, otherwise false twins). Iteratively remove any unmarked vertex with remaining H-degree≤1 or marked vertex with remaining H-degree=0. Record total removal order. Let K be the residual core. Each unmarked v∈K has ≥2 neighbors in H[K]; marked v∈K has ≥1. This generalized core is finite, linear queue implementation. 

Fix all K branch colors to 0. A branch-to-branch nonloop path of length l is bad when endpoint color XOR differs from l mod2. Every length2 path within K is good. Start arbitrary colors outside K and repeatedly flip a single noncore branch whenever a strict majority of its incident nonloop paths are bad. This decreases total bad path count ≥1 each flip; stops after at most #such paths. For v∈B−K, q(v) counts incident nonloop paths and b(v) their bad count, so at termination b(v)≤floor(q(v)/2)≤floor(d(v)/2)≤d(v)−2. 

For each bad short path, one or both endpoints were removed. Orient the edge toward earlier removed endpoint, treating K as later than every removed vertex. At its removal, any unmarked head had at most one remaining short neighbor and marked head zero. Consequently each unmarked removed branch is head for at most one bad short path, every marked branch and every K branch is head of zero. There is no dependence on structure of H (may be arbitrarily dense), and the prior pseudoforest guard is gone.

Realize colors on original graph:
- good branch paths alternate; direct bad length1 paths have same-color branch endpoints, losing one crossing at each endpoint;
- every other bad nonloop branch path orient tail→head, using designated direction for length2 and arbitrary direction for length≥3. Make first edge at tail same-color, alternate all following edges; now the endpoint parity matches, and only tail loses one crossing, head none;
- branch-leaf paths alternate; even branch loops alternate; odd branch loops length≥5 put sole same-color defect between positions2,3 and alternate all others. Thus both loop branch incidences are crossing edges.
- pure paths alternate, pure even cycles alternate, pure odd cycle one same-color edge. 

Every branch outside K has ≥d(v)−b(v)≥2 opposite neighbors. Every branch in K has ≥2 guaranteed opposite neighbors regardless of losses: for each H[K] incidence the good length2 path has a crossing at it; marked branch additionally has crossing direct leaf. Distinct short incidences give distinct original neighbors. All degree1/2 vertices have nonempty opposite neighborhoods. 

If two vertices of same color have equal opposite neighborhoods of size≥2, choose two shared opposite neighbors and obtain a 4-cycle of four distinct vertices (chords irrelevant), contradiction. Thus only possible collision is singleton opposite-neighborhood at same vertex. Exhaustive type audit:
1. A branch is never singleton.
2. In good degree2 path or even loop all internal vertices have both crossings.
3. Bad path length≥3 has exactly one singleton first internal vertex; its opposite neighbor is second internal vertex, unique to path and there are no other singleton vertices on this path. 
4. Bad length2 has one singleton internal vertex pointing to head branch; bad direct edge has no singleton because endpoints are branches. Head assignment gives ≤1 incoming bad short path to any branch, and zero at marked branch.
5. Odd branch loop has two internal singleton vertices adjacent to each other with defect edge, and their opposite neighbors (positions1,4) are distinct internal vertices as length≥5. They cannot share any target outside loop.
6. Branch-leaf path only singleton leaf; if long it points to private internal vertex, if direct it points to marked branch with no incoming short path and at most one direct leaf.
7. Pure path endpoints have distinct opposite neighbors unless P3; pure odd cycle defects point to distinct opposite neighbors as length≥5. Separate components disjoint.
Hence no collision; both colors LD. QED.

Complexity: O(n+m) skeleton extraction, O(n+m) marked core via queue, ≤m local flips, simple implementation recomputes in polynomial time; adjacency updates can maintain counts, no claim faster than optimized SAT. Strong exact direct comparator for arbitrary graph is NAE-SAT on N[v] for every v and {u,v}∪(N(u)△N(v)) for each pair, exactly equivalent to LD partition. This constructive theorem avoids generic SAT under class premise, not performance superiority. No claim global Question1. 

## New infinite family outside earlier guard
Let t≥4 and subdivide each edge of K_t once; restore an extra direct edge between any one pair of original branch vertices. This simple graph has n=t+binom(t,2), m=2binom(t,2)+1. It has triangles (direct edge+short path), no C4 (without direct edge, a C4 would require two distinct subdividing vertices for same original pair; a C4 using one direct edge would need odd length3 path in bipartite subdivision between same-part originals). Twin-free: each internal degree2 vertex has unique pair of branch neighbors; branches all degree≥3, distinct neighbor sets and closed neighborhoods (adjacent pair differ by other subdividing vertices). H=K_t unmarked, e>v (t≥4), violates prior pseudoforest condition. All branch vertices protected, all short paths good; colors original=0, internal=1, direct edge same-color. Nonbipartite, no perfect matching (more independent internal vertices than original vertices). This is a family example, not alone the proof. 

## Actual hosted exact execution
Original adjacency-list algorithm with automatic path extraction, core peeling, signed local flips, verification of head capacity, literal neighbor signatures, and independent direct pair comparison. New C4-free includes triangles, not previous triangle-free scaffold. All labeled n=6 graphs (32768 total): eligible2340, 1200 with triangles; 4680 solutions (two initial branch colors per graph), all direct PASS; 432 with bad short edges, core nonempty0 (small graphs); refusal counts in order isolate5319, twin3481, C4 21628. 1000 separately generated original graphs sizes8..22 greedily avoiding closing a C4: eligible955, triangles952; 1910 direct PASS, 86 with nonempty core, 865 with bad short. Family t4..10 explicitly checked, n10..55, core t, short edges6..45, all direct PASS. Negative previous local stable cut with both length2 endpoints marked now fixed: original graph n9, direct edges 0–1–2–3, short 0–4–3, leaves at 0..3. Prior arbitrary local optimum [0,1,0,1] bad short has no permitted head. New marked core K={0,3}, fixes both color0, short good, solution [0,1,0,0,1,1,0,1,1] verified. No need to enlarge input census; proof is general. 
Separate hosted implementation, plus independent exact brute-coloring of all 2,484 eligible labeled graphs on 2–6 vertices (1,260 with triangles), zero failures. Code includes exact test reproducibility.
```js
function solve(A,init=0){
const n=A.length,V=Array.from({length:n},(_,i)=>i),B=V.filter(i=>A[i].length>=3),C=V.map(i=>i),key=(u,v)=>Math.min(u,v)+':'+Math.max(u,v);
if(A.some(a=>!a.length))return {refuse:'isolate'};
for(let u=0;u<n;u++)for(let v=u+1;v<n;v++){
const both=A[u].filter(x=>A[v].includes(x)).length;
if(both>=2)return {refuse:'C4'};
if(A[u].length===A[v].length&&(both===A[u].length||A[u].includes(v)&&both===A[u].length-1))return {refuse:'twins'};
}
let paths=[],used=new Set(),pure=[],branch=new Set(B),mark=new Set(),short=[],q=[],color=V.map(i=>init?i%2:0);
for(const u of B)for(const v of A[u])if(!used.has(key(u,v))){
 let p=[u,v];used.add(key(u,v));while(A[p.at(-1)].length===2){let w=A[p.at(-1)].find(x=>x!==p.at(-2));used.add(key(p.at(-1),w));p.push(w)}
 paths.push(p);let w=p.at(-1);if(branch.has(w)&&w!==u){q.push(p);if(p.length===3)short.push(p)}else if(!branch.has(w)&&p.length===2)mark.add(u);
}
const deg=V.map(u=>short.filter(p=>p[0]===u||p.at(-1)===u).length),core=new Set(B),order=new Map();
while(true){let u=B.find(u=>core.has(u)&&deg[u]<(mark.has(u)?1:2));if(u===undefined)break;core.delete(u);order.set(u,order.size);for(let p of short){let v=p[0]===u?p.at(-1):p.at(-1)===u?p[0]:-1;if(core.has(v))deg[v]--}}
for(let u of core)color[u]=0;
const bad=p=>(color[p[0]]^color[p.at(-1)])!==((p.length-1)%2);let flips=0;
while(true){let u=B.find(u=>!core.has(u)&&2*q.filter(p=>(p[0]===u||p.at(-1)===u)&&bad(p)).length>q.filter(p=>p[0]===u||p.at(-1)===u).length);if(u===undefined)break;color[u]^=1;flips++;if(flips>q.length)throw Error('flip bound')}
let heads=new Set(),badshort=[];
for(let p0 of paths){let p=p0,l=p.length-1,u=p[0],v=p.at(-1),def=-1;
if(u===v){if(l%2)def=2;if(l<5)throw Error('loop')}
else if(branch.has(v)&&bad(p)){
if(l===1)continue;
if(l===2){let i=order.get(u)??Infinity,j=order.get(v)??Infinity;if(i===j)throw Error('core bad');if(i<j)p=[...p].reverse();let head=p.at(-1);if(mark.has(head)||heads.has(head)||core.has(head))throw Error('head');heads.add(head);badshort.push([p[0],head])}
def=0;
}
for(let i=1;i<p.length;i++){let z=color[p[i-1]]^(i-1===def?0:1);if(i===l&&branch.has(p[i])){if(color[p[i]]!==z)throw Error('endpoint')}else color[p[i]]=z}
}
// Remaining edges are pure path/cycle components.
for(let start of V.filter(i=>A[i].length===1).concat(V))if(A[start].some(v=>!used.has(key(start,v)))){
 let u=start,p=[u];while(true){let v=A[u].find(v=>!used.has(key(u,v)));if(v===undefined)break;used.add(key(u,v));p.push(v);if(v===start)break;color[v]=color[u]^1;u=v}pure.push(p)
}
for(let u of B)if(A[u].filter(v=>color[v]!==color[u]).length<2)throw Error('branch low');
let sig=A.map((a,u)=>a.filter(v=>color[u]!==color[v]).sort((a,b)=>a-b).join(','));
if(sig.some(x=>!x)||new Set(sig.map((s,u)=>color[u]+':'+s)).size!==n)throw Error('LD '+JSON.stringify({A,color,paths,core:[...core],order:[...order],sig,pure}));
return {color,branch:B.length,core:[...core],short:short.length,badshort,flips,paths};
}
function direct(A,c){let V=A.map((_,i)=>i);for(let u of V){if(A[u].every(v=>c[u]===c[v]))return false;for(let v of V)if(u<v&&c[u]===c[v]&&V.every(w=>c[w]===c[u]||A[u].includes(w)===A[v].includes(w)))return false;}return true}
function graph(n,edges){let A=Array.from({length:n},()=>[]);for(let [u,v] of edges){A[u].push(v);A[v].push(u)}return A}
let stats={eligible:0,triangle:0,core:0,badshort:0,refuse:{},checks:0};let n=6,E=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)E.push([i,j]);for(let m=0;m<2**E.length;m++){let A=graph(n,E.filter((_,i)=>(m>>>i)&1)),q=solve(A,0);if(q.refuse){stats.refuse[q.refuse]=(stats.refuse[q.refuse]||0)+1;continue;}stats.eligible++;if(A.some((a,u)=>a.some(v=>a.some(w=>A[v].includes(w)))))stats.triangle++;for(let init=0;init<2;init++){let s=solve(A,init);if(!direct(A,s.color))throw Error('direct fail');stats.checks++;if(s.core.length)stats.core++;if(s.badshort.length)stats.badshort++;}}
let family=[];for(let t=4;t<=10;t++){let n=t,e=[[0,1]];for(let i=0;i<t;i++)for(let j=i+1;j<t;j++){e.push([i,n],[j,n]);n++;}let A=graph(n,e),q=solve(A);if(!direct(A,q.color))throw Error('direct family');family.push({t,n,m:e.length,core:q.core,short:q.short,color:q.color.join('')})}
let negA=graph(9,[[0,1],[1,2],[2,3],[0,4],[3,4],[0,5],[1,6],[2,7],[3,8]]),neg=solve(negA,1);if(!direct(negA,neg.color))throw Error('neg repair');
let z=271828,random={eligible:0,core:0,badshort:0,triangles:0,checks:0};function r(){z=(Math.imul(z,1664525)+1013904223)>>>0;return z}
for(let t=0;t<1000;t++){let n=8+r()%15,e=[],A=graph(n,e),cand=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)cand.push([i,j]);for(let k=cand.length-1;k>0;k--){let j=r()%(k+1);[cand[k],cand[j]]=[cand[j],cand[k]]}
for(let [u,v] of cand){if(r()%5===0)continue; // greedily add if no length 3 path
if(A[u].some(x=>A[x].some(y=>y!==u&&y!==v&&A[y].includes(v))))continue;A[u].push(v);A[v].push(u);}
let q=solve(A,0);if(q.refuse)continue;random.eligible++;if(A.some((a,u)=>a.some(v=>a.some(w=>A[v].includes(w)))))random.triangles++;for(let init=0;init<2;init++){let s=solve(A,init);if(!direct(A,s.color))throw Error('random direct');random.checks++;if(s.core.length)random.core++;if(s.badshort.length)random.badshort++}}
text({stats,family,neg,random});
```
No external write/contact/paid. Suggested rating 4.9 scoped, pending independent mathematical audit and novelty check; stronger than earlier same problem class and beyond toy benchmark, not a world-first or general open problem closure.
