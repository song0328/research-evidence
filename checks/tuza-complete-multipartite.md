# Tuza's triangle packing and cover inequality on all complete multipartite graphs

**Scope:** Only complete multipartite graphs; Chen–Hu stronger four-part ratio credited; not general Tuza conjecture.

**Prior-work review (27 December 2026):** Chen–Hu complete four-part stronger bound and Chahua–Gutiérrez prior via edge coloring credited. The proof here treats arbitrary complete multipartite graphs with coefficient2, historical priority unconfirmed. Primary source: https://arxiv.org/pdf/2612.26692v1.

# Tuza conjecture on arbitrary complete multipartite graphs
Primary context Yuan Chen and Zhiquan Hu, arXiv:2612.26692v1, Dec13 2026, https://arxiv.org/pdf/2612.26692v1. Conjecture1.1: τ(G)≤2ν(G) for every finite simple graph. p1: known for 4-colorable graphs and other restricted classes; Theorem1.6 sharp τ≤6ν/5 for complete 4-partite graphs order≥6. Chahua–Gutiérrez arXiv:2405.11409 / Discrete Applied Mathematics (2025) https://arxiv.org/abs/2405.11409 contains complete4-partite and uses edge coloring for complete split graphs (Prop6); standard Vizing edge-color theorem is key known prior. Targeted searches all complete multipartite, k-partite, 5-partite, Vizing, maxcut, TrureTuring, AFTD, Luminary, aiXiv, Zenodo and exact source title found no prior extending to arbitrary complete multipartite. aiXiv Tuza registry https://aixiv.online/problems/erdos-167 lists many recent results incl all split and 4-partite sharp; not arbitrary complete multipartite as far as read. erdosproblems direct search blocked by robots, so not exhaustive priority check. Not a solution of global conjecture; source's 4-partite ratio stronger and not improved here.

## Theorem
For every finite complete multipartite graph G, there exists a cut of whole partite classes and a triangle packing whose size is at least half of the number of edges not crossing the cut. Thus τ≤2ν on this entire class, with coefficient 2 sharp (K4,K5).

Proof:
If graph has fewer than two nonempty partite classes, it has no edges and statement trivial. Otherwise choose a partition of whole partite classes into sides A,B maximizing product ab, a=|A|≥b=|B|≥1, since every cross edge exists and all cross edges form a complete bipartite graph. Let E_A=|E(G[A])|, E_B likewise, T=E_A+E_B. Deleting both internal edge sets leaves bipartite graph, so τ≤T.
For every part C contained in A of size s, moving whole C to B changes cut product by (a−s)(b+s)−ab=s(a−b−s)≤0. Hence s≥a−b. Each vertex in that part has internal degree a−s≤b, so Δ_A≤b, and Δ_B≤b−1≤a−1.
Elementary packing lemma: if G[X] has proper edge coloring with at most |Y| colors and every cross X-Y edge exists, assign distinct Y vertex to each color, and for every edge uv∈G[X] make triangle uvw(color). Internal edges are distinct, and reused cross edge would imply two internal edges meeting a vertex have same color, impossible. So number of triangles equals number of colored internal edges. Works for any subset of proper coloring. 
If Δ_A≤b−1, Vizing gives ≤b colors for G[A], and ≤a colors for G[B]. We may choose either side to pack its entire internal edge set with opposite vertices, yielding ν≥max(E_A,E_B)≥T/2. No claim to combine both packings.
Remaining case Δ_A=b occurs only if some part C in A has size s=a−b≥1 (because degree equals a−s); moving it to B leaves cut product ab unchanged and swaps side sizes. The original big side has E_A edges; the new big side B∪C (size a) has E'_A=E_B+sb edges, since C independent and completely adjacent to B. The total T is unchanged, and max(E_A,E_B+sb)≥(T+sb)/2. Choose the orientation cut and big side X with larger E. It is a maximum whole-part cut of sizes a,b, so Δ_X≤b by same argument. Vizing gives proper edge coloring of G[X] into ≤b+1 colors (pad empty colors). Drop least-populated class of size L≤E/(b+1)≤ab/[2(b+1)]≤sb/2, since E≤ab/2 by max degree and a=b+s≤s(b+1). Now remaining b colors fit opposite side; packing lemma produces E−L≥(T+sb)/2−sb/2=T/2 triangles. Thus τ≤T≤2ν in all cases. Uses only Vizing for arbitrary simple graphs.
Sharp coefficient all class: K4/K5 known exact. This does not imply constant<2 for large n; not a claim on general cographs or noncomplete multipartite graphs. 
Negative controls: (1) non-optimal cut K5 with sizes4/1 gives Δ_A=3>b=1, and cannot color via b+1, proving maximal whole-part cut matters; (2) splitting color-class part across cut invalidates complete cross property, e.g. K_{2,2,2} split same pair across A/B, can select nonadjacent opposite vertex as color and create nontriangle; (3) no arbitrary mixing of both side packings claimed.
 
## Controls
Hosted JS: all unordered integer partitions of orders1..29 (23,024 cases, including edgeless) arithmetic maxcut by subset-sum and proof inequality; 8,374 exceptional Δ_A=b. 259 actual proper edge-colorings and packing/edge uniqueness checks for n≤12 nonempty cut graphs; DSATUR exact backtrack not implementation of Vizing. 37 direct exact triangle cover and packing recursive comparisons for n≤7 nonempty cut graphs, including K4,K5. 203/259 constructed packings strictly exceeded half T. Negative maxcut/cross-completeness above. 
{
  "ct": 23024,
  "exc": 8374,
  "actual": 259,
  "brute": 37,
  "strict": 203,
  "first": [
    {
      "p": [
        1,
        1,
        1,
        1,
        1
      ],
      "a": 3,
      "b": 2,
      "T": 4,
      "E": 3,
      "discard": 1
    },
    {
      "p": [
        1,
        1,
        1,
        1,
        1,
        1,
        1
      ],
      "a": 4,
      "b": 3,
      "T": 9,
      "E": 6,
      "discard": 1
    },
    {
      "p": [
        1,
        1,
        1,
        1,
        1,
        2
      ],
      "a": 4,
      "b": 3,
      "T": 8,
      "E": 6,
      "discard": 1
    },
    {
      "p": [
        1,
        1,
        1,
        1,
        3
      ],
      "a": 4,
      "b": 3,
      "T": 6,
      "E": 6,
      "discard": 1
    },
    {
      "p": [
        1,
        1,
        1,
        2,
        2
      ],
      "a": 4,
      "b": 3,
      "T": 7,
      "E": 5,
      "discard": 1
    },
    {
      "p": [
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1
      ],
      "a": 5,
      "b": 4,
      "T": 16,
      "E": 10,
      "discard": 2
    }
  ],
  "maxN": 29
}
```js

let ct=0,exc=0,actual=0,brute=0,strict=0,first=[],maxN=0;
function partitions(n,min=1,p=[]){if(n==0){test(p);return}for(let s=min;s<=n;s++)partitions(n-s,s,p.concat(s))}
function edges(ids,g){let E=[];for(let i=0;i<ids.length;i++)for(let j=i+1;j<ids.length;j++)if(g[ids[i]]!=g[ids[j]])E.push([ids[i],ids[j]]);return E}
function color(E,k){let n=E.length,adj=E.map((e,i)=>E.map((f,j)=>i!=j&&e.some(v=>f.includes(v))?j:-1).filter(j=>j>=0)),C=Array(n).fill(-1);
function dfs(t){if(t==n)return true;let p=-1,bs=-1,bd=-1,ban=0;for(let i=0;i<n;i++)if(C[i]<0){let b=0;for(let j of adj[i])if(C[j]>=0)b|=1<<C[j];let s=0;for(let z=b;z;z&=z-1)s++;if(s>bs||s==bs&&adj[i].length>bd){p=i;bs=s;bd=adj[i].length;ban=b}}let used=C.reduce((m,c)=>Math.max(m,c),-1);for(let c=0;c<Math.min(k,used+2);c++)if(!(ban>>c&1)){C[p]=c;if(dfs(t+1))return true;C[p]=-1}return false}
if(!dfs(0))throw Error("color");return C}
function test(p){ct++;let n=p.reduce((a,b)=>a+b,0),a=0,b=0,mask=0,best=-1;maxN=Math.max(n,maxN);let choices=new Map([[0,0]]);p.forEach((s,i)=>{for(let [t,q] of [...choices])if(!choices.has(t+s))choices.set(t+s,q+2**i)});for(let [t,q] of choices)if(t>=n-t&&t*(n-t)>best){a=t;b=n-t;mask=q;best=t*(n-t)}if(b==0)return;
let aP=[],bP=[],g=[],A=[],B=[];p.forEach((s,i)=>{let side=Math.floor(mask/2**i)%2;(side?aP:bP).push(s);for(let k=0;k<s;k++){(side?A:B).push(g.length);g.push(i)}});
let ea=(a*a-aP.reduce((z,x)=>z+x*x,0))/2,eb=(b*b-bP.reduce((z,x)=>z+x*x,0))/2,T=ea+eb,da=a-Math.min(...aP),db=b-Math.min(...bP);if(da>b||db>=a)throw Error("maxcut");
let U=A,V=B,k=b,E=ea,exception=da==b;
if(!exception){if(eb>ea){U=B;V=A;k=a;E=eb}}else{exc++;let s=a-b,part=p.findIndex((x,i)=>x==s&&Math.floor(mask/2**i)%2);if(part<0)throw Error("move");if(eb+s*b>ea){let J=A.filter(v=>g[v]==part);U=B.concat(J);V=A.filter(v=>g[v]!=part);E=eb+s*b}if(2*(E-Math.floor(E/(b+1)))<T)throw Error("arith");k=b+1;if(first.length<6&&p.length>=5)first.push({p,a,b,T,E,discard:Math.floor(E/(b+1))})}
if(n<=12){let EE=edges(U,g);if(EE.length!=E)throw Error("edgecount");let C=color(EE,k),drop=-1;if(exception){let counts=Array(k).fill(0);C.forEach(c=>counts[c]++);drop=counts.indexOf(Math.min(...counts))}
let cols=Array.from({length:k},(_,i)=>i).filter(i=>i!=drop),seen=new Set(),tr=0;for(let i=0;i<EE.length;i++)if(C[i]!=drop){let[u,v]=EE[i],w=V[cols.indexOf(C[i])];if(w===undefined||g[u]==g[v]||g[u]==g[w]||g[v]==g[w])throw Error("triangle");for(let [a,b] of [[u,v],[u,w],[v,w]]){let id=Math.min(a,b)*n+Math.max(a,b);if(seen.has(id))throw Error("reuse");seen.add(id)}tr++}
if(2*tr<T)throw Error("packing");actual++;if(2*tr>T)strict++;
if(n<=7){let EL=edges(Array.from({length:n},(_,i)=>i),g),id=new Map(EL.map(([u,v],i)=>[u*n+v,i])),tri=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)for(let l=j+1;l<n;l++)if(g[i]!=g[j]&&g[i]!=g[l]&&g[j]!=g[l])tri.push((1<<id.get(i*n+j))|(1<<id.get(i*n+l))|(1<<id.get(j*n+l)));
let N=EL.length,covermemo=new Map(),packmemo=new Map();function cover(used){if(covermemo.has(used))return covermemo.get(used);let t=tri.find(t=>!(t&used));if(t===undefined)return 0;let z=N;for(let x=t;x;x&=x-1)z=Math.min(z,1+cover(used|(x&-x)));covermemo.set(used,z);return z}
function pack(used){if(packmemo.has(used))return packmemo.get(used);let T=tri.filter(t=>!(t&used));if(!T.length)return 0;let e=T[0]&-T[0],z=pack(used|e);for(let t of T)if(t&e)z=Math.max(z,1+pack(used|t));packmemo.set(used,z);return z}
let tau=cover(0),nu=pack(0);if(tau>T||tr>nu||tau>2*nu)throw Error("direct");brute++}
}}
for(let n=1;n<=29;n++)partitions(n);return{ct,exc,actual,brute,strict,first,maxN}

```
 
