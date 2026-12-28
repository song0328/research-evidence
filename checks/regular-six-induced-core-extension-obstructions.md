# Regular induced subgraphs on six vertices: exact extension obstructions and a transversal restriction

## Problem and scope

Let $N_6$ be the least order of a finite simple graph that guarantees a regular induced subgraph on exactly six vertices. The published bounds are $28\leq N_6\leq52$. Dyson and McKay report that their 16 known examples on 27 vertices contain the lexicographic product $C_5[C_5]$. Dyson's later paper classifies the graphs of orders 24 and 25 with neither a regular-six subgraph nor a five-clique nor an independent five-set: each order has one isomorphism class.

Sources: [Dyson–McKay, Ramsey numbers for regular induced subgraphs, §5](https://arxiv.org/html/2604.08215v1), [Dyson, Upper bounds for Ramsey numbers for regular induced subgraphs of order six, Theorem 3.1 and Table 3](https://arxiv.org/html/2612.14762v1). We rely on the latter classification as published, rather than claiming to repeat its census. The paper also describes compatible-row methods (§4).

We verify three exact obstructions:
1. A graph containing induced $C_5[C_5]$ cannot have three additional vertices without inducing a regular six-set.
2. If $D$ is obtained by deleting one vertex of $C_5[C_5]$ and adding an isolate, a regular-six-free graph containing $D$ and two extra vertices must restore an induced $C_5[C_5]$. Thus three extra vertices are impossible.
3. If $P$ is $C_5[C_5]$ with one vertex deleted, four additional vertices are impossible.

Consequently, in a hypothetical 28-vertex regular-six-free graph, if $S$ hits all five-cliques and $T$ hits all independent five-sets, then $|S\cup T|\geq5$. Otherwise deleting their union leaves at least 24 vertices; any 24 of them form the unique classified graph $P$, contradicting item 3. This is a global **necessary condition**, not a proof of nonexistence of every 28-vertex example.

## Proof and exact verification

Write the original 25 vertices as ordered pairs in Z/5Z × Z/5Z. Adjacency holds between neighboring outer cycle classes, or between neighboring inner vertices in the same class. For a new vertex with adjacency mask $x$, a five-set $U$ of old vertices with degrees $d_i$ would become regular of degree $r$ if $d_i+x_i=r$ and $\sum_i x_i=r$. Therefore $4r=\sum_i d_i$. When integral and feasible, this gives exactly one prohibited restriction of the new adjacency mask on that five-set. Generate every such restriction. An exact binary recursive search enumerates all masks avoiding this list, with no symmetry assumption. Unit restriction propagation is valid because a forbidden full assignment is being avoided; all remaining binary decisions are exhaustively split.

For each pair of actual admissible masks (including repetitions), both choices of the mutual edge are tested on every four-set of old vertices. A regular six-set containing the two new vertices exists exactly when each of the six induced degrees equals the same number. One-point and old-core tests already exclude regular six-sets using fewer than two new vertices.

The exact classes are:
- Original core: 26 low masks (empty or two nonadjacent vertices in one module), 26 high masks (universal or missing two adjacent vertices in one module). Every same-class pair is forbidden, both mutual-edge values. Conceptually two low masks leave three untouched outer modules; choose two nonadjacent modules and suitable inner pairs to construct an empty six-set or three disjoint edges. High is the complementary argument with the self-complementarity isomorphism.
- Deleted-plus-isolate core: 93 masks, of which exactly one (binary mask 16253433 in the indexing below) restores the deleted vertex; the other 92 have 21–25 neighbors. All admissible two-mask states contain exactly one restoration mask. Two copies of the restoration are impossible. Therefore three additional vertices cannot coexist.
- Deleted core without the isolate: 93 masks, 46 low with at most three neighbors, 46 high with at least 21 neighbors, one restoration. The two-mask test forbids all 4,326 same-category states, including both internal-edge choices and repetitions. Thus four added vertices force two in the same category, contradiction.

The following independent dependency-free program generates the cores, checks every old six-set, generates all forbidden five-set restrictions, exactly branches on all 24/25 binary variables, and checks every two-new-vertex state. In particular it does not use the original symmetry-orbit enumeration or any solver timeout. It verifies the classification premise for the displayed representative $P$, not the cited uniqueness census.

```js
function check(mode){
const n=mode==='P'?24:25;
function edge(a,b){if(a===b)return false;if(mode==='D'&&(a===24||b===24))return false;if(mode!=='F'){a++;b++;}let i=Math.floor(a/5),j=Math.floor(b/5);return i===j?[1,4].includes((a%5-b%5+5)%5):[1,4].includes((i-j+5)%5)}
function comb(k,f){function go(st,R){if(R.length===k){f(R);return}for(let i=st;i<=n-(k-R.length);i++)go(i+1,R.concat(i))}go(0,[])}
const mask=R=>R.reduce((s,a)=>s|(1<<a),0),dg=R=>R.map(a=>R.reduce((s,b)=>s+ +edge(a,b),0));
let clauses=[],four=[],n6=0,n5=0,hom5=0;
comb(6,R=>{let d=dg(R);if(d.every(x=>x===d[0]))throw Error('regular6 in core');n6++});
comb(5,R=>{let d=dg(R);if(d.every(x=>x===0)||d.every(x=>x===4))hom5++;n5++;let S=d.reduce((s,x)=>s+x,0);if(S%4===0){let r=S/4,x=d.map(a=>r-a);if(x.every(a=>a===0||a===1)&&x.reduce((s,a)=>s+a,0)===r)clauses.push([mask(R),mask(R.filter((_,i)=>x[i]))])}});
if(mode==='P'&&hom5)throw Error('not (5,5) core');
comb(4,R=>four.push({R,M:mask(R),d:dg(R)}));
let full=(1<<n)-1,sol=[],nodes=0;
function search(A,V,cla){nodes++;let cl=[],counts=Array(n).fill(0),unit=null;for(let [m,f] of cla){if((V&m&A)!==(f&A))continue;let rem=m&~A;if(!rem)return;cl.push([m,f]);if(!(rem&(rem-1)))unit=[rem,f];for(let i=0;i<n;i++)if(rem>>i&1)counts[i]++}
if(!cl.length){let R=full^A;for(let u=R;;u=(u-1)&R){sol.push(V|u);if(!u)break}return}
if(unit){let [b,f]=unit;return search(A|b,V|((~f)&b),cl)}
let best=0;for(let i=1;i<n;i++)if(counts[i]>counts[best])best=i;let b=1<<best;search(A|b,V,cl);search(A|b,V|b,cl)}
search(0,0,clauses);
let pop=new Uint8Array(8192);for(let i=0;i<8192;i++)pop[i]=i.toString(2).replace(/0/g,'').length;let wt=x=>pop[x&8191]+pop[x>>>13];
let cat=x=>mode==='F'?(wt(x)<=2?0:wt(x)>=23?1:9):mode==='D'?(x===16253433?0:wt(x)>=21?1:9):wt(x)<=3?0:wt(x)>=21?1:x===16253433?2:9;
let allowed=0,sameForbidden=0,allowedSame=0;for(let i=0;i<sol.length;i++)for(let j=i;j<sol.length;j++)for(let e=0;e<2;e++){let s=sol[i],t=sol[j],bad=false;for(let {R,M,d} of four){let r=wt(s&M)+e;if(r!==wt(t&M)+e)continue;if(R.every((v,k)=>d[k]+(s>>v&1)+(t>>v&1)===r)){bad=true;break}}if(!bad){allowed++;if(cat(s)===cat(t))allowedSame++}else if(cat(s)===cat(t))sameForbidden++}
let category={};for(let x of sol)category[cat(x)]=(category[cat(x)]??0)+1;
let result={mode,n6,n5,hom5,clauses:clauses.length,nodes,solutions:sol.length,category,allowed,sameForbidden,allowedSame};if(allowedSame||category[9]||new Set(sol).size!==sol.length)throw Error(JSON.stringify(result));return result
}
const out=['F','D','P'].map(check);if(out[0].solutions!==52||out[0].allowed!==1352||out[1].solutions!==93||out[1].allowed!==52||out[2].solutions!==93||out[2].allowed!==4204)throw Error('census mismatch');console.log(JSON.stringify(out));
```

Verified counts: full core 4,250 singleton prohibitions, 52 actual masks, 1,352 compatible two-vertex states; deleted-plus-isolate 4,135 prohibitions, 93 masks, 52 compatible states; deleted core 3,400 prohibitions, 93 masks, 4,204 compatible states; no same-category compatible states in any family. The three complete independent recursive searches visited 1,862, 1,404 and 2,559 nodes respectively. These counts are supporting exact checks, not a claim of speed superiority.

The results do not change the numerical bounds on (N_6), establish a historical first, or prove that these approaches beat specialist graph compatibility methods.
