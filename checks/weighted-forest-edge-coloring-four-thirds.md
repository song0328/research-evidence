# Sharp four-thirds bound for weighted edge coloring of forest-base multigraphs above 1/3

## Scope and prior work

[Gajjala and Khan, Asymptotically Optimal Weighted Edge Colorings via Local Bin Packing](https://arxiv.org/html/2611.03190v1), November 2026, §5.2 Proposition 5.2 gives an exact lower family with local bin packing K=3N and weighted chromatic index 4N, underlying tree degree three, all weights>1/3. Their general bipartite upper is 1.62+o(1); harmonic rounding restricted to weights>1/3 gives 1.5+o(1). Sannyasi's [Improved Approximation Algorithms for Weighted Edge Coloring of Graphs](https://arxiv.org/abs/2012.15056) gives a general tree-multigraph bound. We match the lower coefficient in the full forest-base class with weights in (1/3,1], arbitrary mixed bundles. No claim for lower weights or cyclic base, general conjectures, historical priority or external peer review.

## Theorem

For finite loopless multigraph G whose underlying simple graph is a forest, weighted edge coloring means each vertex's incident edges of one color have total weight ≤1. Let K be the maximum, over vertices, of the minimum number of unit bins for incident weights. If all weights>1/3 then χ'_w(G)≤ceil(4K/3). The algorithm constructs such a coloring in polynomial time for explicit rational input.

### Two-sided shared packets

Call weights >1/2 heavy and the others light. Each legal bin has at most two items; two light items always fit and two heavies never fit. At a vertex with H heavy and L light edges, let an optimal bin packing have M heavy/light pairs. Its bin count is H+ceil((L−M)/2)≤K, where M≤min(H,L). For each physical parallel bundle e let m_e be its light count and M_e count original local heavy/light pairs whose light lies in e.

Fix any maximal matching of compatible heavy/light items within each bundle, using the same actual physical pair packets at both endpoints. Let h_e be number of these in e and h=Σ h_e incident at the vertex; remove their items from subsequent local pairing. At most 2h original heavy/light pairs are lost. Among pairs whose light is in e at most h+h_e are lost (h possible removed heavies, h_e removed lights in e). With M^r and M^r_e surviving original pairs, M^r≥M−2h and M^r_e≥M_e−h−h_e. Maximality forbids any residual compatible heavy/light pair within one bundle.

For residual light count ell_e=m_e−h_e, form p_e=floor(ell_e/3) doubled packets from its largest 2p_e lights; leave smallest ell_e−2p_e singletons. Common packet partition identical at both endpoints. Select ceil(M^r_e/3) surviving heavy partners from e, ordered by their original light weights, and pair with smallest available singleton lights of e. Each substituted light is no heavier than its old partner; sufficient singletons exist since ell_e−2p_e≥ceil(ell_e/3)≥ceil(M^r_e/3). Heavy partners distinct; bundle identities different. Write M'≥M^r/3 for total retained heavy/light matches.

Use private bins for all prepacked heavy/light and doubled light packets, and heavy singletons unless paired above. Remaining light singletons may pair only across distinct bundles. If U_e=ell_e−2p_e−ceil(M^r_e/3) remain in e and U=ΣU_e, they need exactly max(ceil(U/2),max_e U_e) bins. A dominant pool can pair against all others; otherwise pair half-offset in a contiguous ordering of pools, removing one from a largest pool first if U odd. Therefore local number is T_v=H+P+max(ceil(U/2),max U_e), P=Σp_e.

First branch:
T≤H+ceil((L−h−M')/2)≤H+(L−M/3−h/3)/2+1/2≤4K/3+1/2,
using M^r≥M−2h and 2H+L≥3M.

For second branch let r_e=ell_e mod 3. Then P=(L−h−Σr_e)/3, ell_e−2p_e=(m_e−h_e+2r_e)/3. Use M^r_e≥M_e−h−h_e and 2r_e−Σr_j≤2:
H+P+U_e ≤ H+(L+m_e−M_e)/3+2/3 ≤ 4K/3+2/3.
The latter follows because (H−M)+(L−m_e−(M−M_e))≥0. Integer T_v≤floor((4K+2)/3)=ceil(4K/3).

### Tree gluing and sharpness

Each local bin uses at most one packet from any bundle; packet partitions were fixed on actual edges globally. Root each tree. Inject the root bins into the common color palette. At any child, its parent-bundle packets already carry distinct colors and appear in distinct child bins. Match these bins to those colors, then inject the remaining bins into unused colors. No other incident bundle is preassigned in a tree, so the procedure completes with each weighted constraint verified.

For sharpness, the source's path of length m=2N, descending light weights w_i in (1/3,1/2), private leaves weights 1−w_i (last leaf unit), and 2N copies per bundle has K=3N. One color includes at most m+1 actual edges: assign a single path copy to its right vertex, two copies to both endpoints; no vertex receives two assignments or simultaneously an assigned leaf due to weight inequalities. Count gives ceil(2N(2m+1)/(m+1))=4N. Separate palettes for leaf bundles and path bundles attain 4N. The lower construction is the source's, not newly claimed. Mixed bundles and unbounded degree are included in the new upper.

## Independent finite checks

7256 explicit path instances (all pairs of 84 multisets of three weights from 0.4 through 1.0 and 200 four-bundle controls), 44736 actual edges, 82394 local bins, 8089 mixed bundles counted across cases, 31 simultaneous tight loss checks. Source lower per-color maxima independently counted for N=1..5. These check the proof's actual physical gluing; no claim of optimality on every instance or of solving arbitrary weights.

```js

function audit(){
const A=(b,m)=>{if(!b)throw Error(m)};
let cases=0,physical=0,bins=0,mixed=0,lossEq=0,lower=[];
function solve(weights,D=10){
let n=weights.length+1,edges=[],bundles=weights.map((ws,i)=>ws.map(w=>{let idx=edges.length;edges.push({w,i});return idx;})),packs=[],res=weights.map(()=>[]),removed=new Set(),h=[];
let packet=(is,k)=>{let z=packs.length;packs.push({is,k,w:is.reduce((s,i)=>s+edges[i].w,0)});return z};
for(let k=0;k<bundles.length;k++){
let B=bundles[k],H=B.filter(i=>edges[i].w*2>D),L=B.filter(i=>edges[i].w*2<=D).sort((a,b)=>edges[a].w-edges[b].w);
let hh=0;for(let i of H){let j=L.findLastIndex(j=>edges[i].w+edges[j].w<=D);if(j>=0){let t=L.splice(j,1)[0];removed.add(i);removed.add(t);packet([i,t],k);hh++;}}h.push(hh);
for(let i of H)if(!removed.has(i))packet([i],k);
let p=Math.floor(L.length/3),t=L.length-2*p;
for(let j=0;j<t;j++)res[k].push(packet([L[j]],k));for(let j=t;j<L.length;j+=2)packet(L.slice(j,j+2),k);
if(B.some(i=>edges[i].w*2>D)&&B.some(i=>edges[i].w*2<=D))mixed++;
}
let packOf=[];packs.forEach((p,k)=>p.is.forEach(i=>packOf[i]=k));
let loc=[],K=0;for(let v=0;v<n;v++){
let B=[v-1,v].filter(k=>k>=0&&k<bundles.length),I=B.flatMap(k=>bundles[k]),H=I.filter(i=>edges[i].w*2>D),L=I.filter(i=>edges[i].w*2<=D);let best=[];
function rec(t,used,ms){if(t===H.length){if(ms.length>best.length)best=ms.slice();return;}rec(t+1,used,ms);for(let j of L)if(!used.has(j)&&edges[H[t]].w+edges[j].w<=D){used.add(j);rec(t+1,used,[...ms,[H[t],j]]);used.delete(j);}}
rec(0,new Set(),[]);K=Math.max(K,H.length+Math.ceil((L.length-best.length)/2));let m=best.length,M=best.filter(([i,j])=>!removed.has(i)&&!removed.has(j)),hh=B.reduce((s,k)=>s+h[k],0);A(M.length>=m-2*hh,"whole loss");let used=new Set(),out=[];
for(let k of B){let old=best.filter(([i,j])=>edges[j].i===k),r=M.filter(([i,j])=>edges[j].i===k).sort((x,y)=>edges[x[1]].w-edges[y[1]].w);A(r.length>=old.length-hh-h[k],"part loss");if(r.length===old.length-hh-h[k]&&M.length===m-2*hh&&hh>0)lossEq++;
for(let t=0;t<Math.ceil(r.length/3);t++){let i=packOf[r[t][0]],j=res[k][t];A(packs[i].k!==packs[j].k&&packs[i].w+packs[j].w<=D,"replace");out.push([i,j]);used.add(i);used.add(j);}}
let left=B.map(k=>res[k].filter(i=>!used.has(i)));if(left.length===2)while(left[0].length&&left[1].length){let i=left[0].pop(),j=left[1].pop();out.push([i,j]);used.add(i);used.add(j);}
for(let i of new Set(I.map(i=>packOf[i])))if(!used.has(i))out.push([i]);
A(out.every(b=>b.reduce((s,j)=>s+packs[j].w,0)<=D&&new Set(b.map(j=>packs[j].k)).size===b.length),"local");loc.push(out);bins+=out.length;
}
let T=Math.ceil(4*K/3);A(loc.every(b=>b.length<=T),"bound");
let colors=Array(packs.length).fill(-1);
for(let v=0;v<n;v++){let occupied=new Set(),rest=[];for(let b of loc[v]){let c=b.find(i=>colors[i]>=0);if(c===undefined)rest.push(b);else{A(!occupied.has(colors[c])&&b.every(i=>colors[i]<0||colors[i]===colors[c]),"tree matching");occupied.add(colors[c]);b.forEach(i=>colors[i]=colors[c]);}}
for(let b of rest){let c=0;while(occupied.has(c))c++;A(c<T,"colors");occupied.add(c);b.forEach(i=>colors[i]=c);}}
for(let v=0;v<n;v++){let load=Array(T).fill(0);edges.forEach((e,i)=>{if(e.i===v||e.i+1===v)load[colors[packOf[i]]]+=e.w});A(load.every(x=>x<=D),"raw weighted color");}physical+=edges.length;cases++;
}
let W=[];for(let a=4;a<=10;a++)for(let b=a;b<=10;b++)for(let c=b;c<=10;c++)W.push([a,b,c]);for(let x of W)for(let y of W)solve([x,y]);
let seed=123;const rand=n=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)%n);for(let q=0;q<200;q++)solve(Array.from({length:4},()=>Array.from({length:1+rand(4)},()=>4+rand(7))));
for(let N=1;N<=5;N++){
let m=2*N,D=6*(m+1),w=Array.from({length:m},(_,i)=>2*(m+1)+m-i),L=w.map(x=>D-x).concat(D);
let states=new Map([[0,0]]);for(let i=0;i<=m;i++){let next=new Map();for(let [left,c] of states)for(let right=0;right<=(i<m?2:0);right++)for(let leaf=0;leaf<=1;leaf++){if((i>0?left*w[i-1]:0)+(i<m?right*w[i]:0)+leaf*L[i]>D)continue;next.set(right,Math.max(next.get(right)??-1,c+right+leaf))}states=next}A(states.get(0)===m+1,"source single color");lower.push({N,maxPerColor:states.get(0),lower:Math.ceil(2*N*(2*m+1)/(m+1)),local:3*N});
}
return {cases,physical,bins,mixed,lossEq,lower};
}
console.log(audit());
```
