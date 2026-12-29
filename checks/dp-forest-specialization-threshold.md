# A superpolynomial threshold for the forest specialization of bipartite DP-color functions

## Scope and prior work

Kaul, Mudrock, Sharma and Ullyot, [The DP Color Function of Bipartite Graphs](https://arxiv.org/html/2608.02335v1), August 2026, Theorem 3, establish eventual equality with the forest specialization of the Tutte polynomial and ask in §1.3 whether a uniform polynomial threshold in the number of vertices suffices. We give a negative answer: for complete bipartite graphs the threshold is at least exp(Ω(√n)). We also derive a complementary exp(O(n)) ceiling from the earlier recursive labeling construction of [Kane, Lovett and Rao](https://arxiv.org/pdf/1702.05773), Theorems 1.2 and 1.4. Their stronger restricted additive-label lower bound applies to abelian translations, not arbitrary permutations. Neither historical priority nor external peer review is asserted.

## Strict equality criterion

Let G be a finite simple bipartite graph on n vertices and m≥1 edges. Write F_G(q)=Σ_{F forest}(-1)^|F|q^(n−|F|), with forests spanning all vertices. A full q-fold DP cover consists of perfect matchings on each adjacent pair of lists. For each transversal f, let E_f be the set of violated base edges. Every forest F has exactly q^(n−|F|) transversals satisfying its edge matchings, by root choice and propagation.

Fix an edge order. Call a broken circuit B active in E_f if B=C−e for a simple cycle C⊆E_f, e=max C. On subsets S⊆E_f containing an active broken circuit, toggle the least eligible closing edge e. Its eligibility and all lower-ranked candidates are unchanged, so this is a sign-reversing involution. Surviving subsets are forests containing no active broken circuit. Therefore the difference Δ between the cover's proper-coloring count and F_G(q) is the sum of (-1)^(|F|+1) over pairs (f,F), where F⊆E_f is a forest containing an active broken circuit.

Every broken circuit is odd because G is bipartite, and it determines the cycle uniquely in a simple graph. Let h_C be the number of fixed points of the matching permutation around C; S_B=h_C q^(n−|B|−1) counts transversals satisfying C. The distinct positive terms F=B contribute Σ_B S_B. If an active B is contained in a forest extension F with j more edges, the exact count satisfying F and its closing edge is S_B/q^j: the tree component containing B retains h_C root choices; all other components have unrestricted root choices. Every negative term contains at least one active B. Charging to all such B and all extensions (even positive ones is safe) bounds the negative magnitude by [(1+1/q)^m−1]Σ_B S_B. Hence

Δ ≥ [2−(1+1/q)^m]Σ_B S_B.

When q≥2m, the bracket is positive. Thus equality holds for a full cover iff every simple cycle has no matching-consistent transversal (cycle-shattering). Partial matchings can be completed without increasing the number of proper colorings; finite minimization over full covers gives P_DP(G,q)=F_G(q) iff a cycle-shattering full cover exists at q≥2m. Empty graphs are trivial.

## Arbitrary-permutation lower bound

For a full lift of K_{d,d}, discard within-list edges. Its ordinary cross-list graph has N=2dq vertices, symmetric d-regular adjacency A, and PSD B=A². Let P_c be projection onto the base color/list. Local bijectivity gives Σ_c P_cBP_c=dI: a two-step walk that stays in one base list must backtrack.

If there is no cycle with all base colors distinct, every rooted closed walk of length 2k (k≥2, with final repeated root excluded from the cyclic positions) has a repeated-color position pair. Its two positions have equal parity, so there are k(k−1) possible pairs. For gap 2r the count is D_r=Σ_c tr(P_c B^r P_c B^(k−r)). In an eigenbasis of B, D_r is a nonnegative weighted sum of λ_i^r λ_j^(k−r), convex and symmetric on [1,k−1], with zero eigenvalue terms identically zero there. Thus D_r≤D_1=d tr(B^(k−1)). The union bound gives tr B^k≤k(k−1)d tr B^(k−1). Hölder and the eigenvalue d² imply d≤k(k−1)N^(1/k). Choosing k=max(2,ceil(log N/2)) yields q≥exp(2√d/e−2)/(2d).

A rainbow lifted cycle exactly corresponds to a matching-consistent transversal of its base cycle. Consequently, for every integer 2d²≤q<exp(2√d/e−2)/(2d), P_DP(K_{d,d},q)>F_{K_{d,d}}(q). For all sufficiently large d this interval contains values greater than any proposed polynomial in n=2d. This does not refute eventual polynomiality; it rules out a uniform polynomial threshold for the known bipartite forest specialization.

## Complementary uniform upper bound (using prior labeling construction)

Let h be a power of 2 padding the two base parts; h<2n. Kane–Lovett–Rao's recursive unit labels of dimension 3h work for alternating signed circulations over F_p for p=2 or 3: if a simple cycle crosses column halves, a row with one neighbor in each supplies a unique ±1 coordinate in block one; if columns stay on one side but rows cross, block two supplies a unique ±1 coordinate; otherwise recurse in a quadrant. At h=2 distinct unit labels suffice. Translate along these labels on alphabet F_p^(3h), restricting from K_{h,h}. This is a cycle-shattering cover. The disjoint alphabet-block union of covers preserves shattering. Since a=2^(3h), b=3^(3h) are coprime, every integer q≥(a−1)(b−1) is a nonnegative combination: choose b's multiplier in [0,a−1] by residue mod a; the remaining multiple of a is greater than −a and hence nonnegative. At q≥max(2m,(a−1)(b−1)), strict equality gives the uniform exp(O(n)) ceiling. The recursive labels are credited to their original authors.

## Independent finite checks

The symbolic proofs above establish the general result; finite checks are complementary. Literal anti-edge/transversal enumeration, active broken-circuit forest sums, and closed-walk position counts independently checked 81 covers, 102059 transversals, 76464 walks, 8336 edge subsets, 1080 position-pair checks. The signed prior construction was separately checked on all 4160 distinct simple cycles of K_{d,d}, d=2..5, modulo 2,3,5.

```js

function audit(){
 const A=(x,m)=>{if(!x)throw Error(m)},pow=(a,b)=>BigInt(a)**BigInt(b);
 let cases=0,assign=0,walks=0,strict=0,shatter=0,edgeSets=0,tracePairs=0;
 function test(d,e,q,ps,walkK){
  const n=d+e, ed=[];for(let i=0;i<d;i++)for(let j=0;j<e;j++)ed.push([i,d+j]);
  const m=ed.length,M=1<<m,forests=[], cyc=[];
  for(let s=0;s<M;s++){
   const parent=Array.from({length:n},(_,i)=>i),find=i=>parent[i]===i?i:find(parent[i]),dg=Array(n).fill(0);let isForest=true,cnt=0;
   for(let i=0;i<m;i++)if(s>>i&1){const [u,v]=ed[i];dg[u]++;dg[v]++;cnt++;if(find(u)===find(v))isForest=false;else parent[find(u)]=find(v);}
   if(isForest)forests.push([s,cnt]);else if(dg.every(x=>x===0||x===2)&&new Set(dg.map((x,i)=>x?find(i):-1).filter(x=>x>=0)).size===1)cyc.push([s,s^(1<<Math.floor(Math.log2(s)))]);
  }
  let F=forests.reduce((z,[s,c])=>z+(c%2?-1n:1n)*pow(q,n-c),0n),proper=0n,base=0n,positive=0n,negative=0n;
  let X=Array(n).fill(0);
  for(let t=0;t<q**n;t++){
    let a=t;for(let i=0;i<n;i++){X[i]=a%q;a=Math.floor(a/q)}
    let mask=0;for(let i=0;i<m;i++)if(ps[i][X[ed[i][0]]]===X[ed[i][1]])mask|=1<<i;
    proper+=mask===0?1n:0n;assign++;
    let active=cyc.filter(([s])=>(s&mask)===s);
    base+=BigInt(active.length);
    for(let [s,c] of forests)if((s&mask)===s&&active.some(([,b])=>(s&b)===b)){if(c%2)positive++;else negative++}
  }
  A(proper-F===positive-negative,"literal Whitney");A(positive>=base,"base");
  if(q>=2*m){A((proper-F)*pow(q,m)>=(2n*pow(q,m)-pow(q+1,m))*base,"strict lower");A((proper===F)===(base===0n),"strict iff");strict++;}
  if(base===0n)shatter++;
  if(walkK){const N=n*q, adj=Array.from({length:N},()=>[]);
  for(let i=0;i<m;i++)for(let x=0;x<q;x++){let u=ed[i][0]*q+x,v=ed[i][1]*q+ps[i][x];adj[u].push(v);adj[v].push(u);}
  const bcolor=x=>Math.floor(x/q),k=walkK,gaps=Array(k-1).fill(0),pairCount=Array.from({length:2*k},()=>Array(2*k).fill(0));let cnt=0,non=0;
  for(let s=0;s<N;s++){function dfs(p){if(p.length===2*k){if(!adj[p.at(-1)].includes(s))return;cnt++;const c=p.map(bcolor);if(new Set(c).size<c.length)non++;for(let r=1;r<k;r++)if(c[0]===c[2*r])gaps[r-1]++;for(let i=0;i<2*k;i++)for(let j=i+1;j<2*k;j++)if(c[i]===c[j])pairCount[i][j]++;return;}for(let v of adj[p.at(-1)])dfs([...p,v]);}dfs([s]);}
  A(gaps.every(x=>x<=gaps[0]),"gap max brute");for(let i=0;i<2*k;i++)for(let j=i+1;j<2*k;j++){A(pairCount[i][j]===((j-i)%2===0?gaps[(j-i)/2-1]:0),"rotation");tracePairs++;}
  A(non<=k*(k-1)*gaps[0],"union");if(d===e&&base===0n)A(cnt===non,"no rainbow");walks+=cnt;
  }
  cases++;edgeSets+=M;
 }
 for(let bits=0;bits<64;bits++)test(2,3,2,Array.from({length:6},(_,i)=>bits>>i&1?[1,0]:[0,1]),3);
 for(let q of [8,9,12]){const id=Array.from({length:q},(_,i)=>i),rot=id.map(x=>(x+1)%q),swap=id.slice();[swap[0],swap[1]]=[swap[1],swap[0]];for(let p of [id,rot,swap])test(2,2,q,[id,id,id,p],0);}
 for(let z=0;z<8;z++){let q=3, ps=Array.from({length:9},(_,i)=>Array.from({length:q},(_,j)=>(j+((i*i+z*i+z)%3))%3));test(3,3,q,ps,3)}
 return {cases,assign,walks,strict,shatter,edgeSets,tracePairs};
}

console.log(audit());

function check(){
const A=(b,m)=>{if(!b)throw Error(m)};
function seq(n,k){if(!k)return [[]];const o=[];for(const a of seq(n,k-1))for(let i=0;i<n;i++)if(!a.includes(i))o.push([...a,i]);return o}
function gamma(n,x,y){if(n===2){const a=Array(6).fill(0);a[2*x+y]=1;return a;}let h=n/2,a=Array(n+h).fill(0);if(y<h)a[x]=1;if(x<h)a[n+y%h]=1;return [...a,...gamma(h,x%h,y%h)]}
let result=[];
for(let d=2;d<=5;d++){
let n=2**Math.ceil(Math.log2(d)),G=Array.from({length:d},(_,x)=>Array.from({length:d},(_,y)=>gamma(n,x,y))),ct=0;
for(let k=2;k<=d;k++)for(let xs of seq(d,k))if(xs[0]===Math.min(...xs))for(let ys of seq(d,k))if(ys[0]<ys[k-1]){
  let s=Array(3*n).fill(0);for(let l=0;l<k;l++)for(let t=0;t<s.length;t++)s[t]+=G[xs[l]][ys[l]][t]-G[xs[(l+1)%k]][ys[l]][t];for(let p of [2,3,5])A(s.some(x=>x%p!==0),"cycle");ct++;
}result.push({d,padded:n,cycles:ct});
}
return result;
}

console.log(check());
```
