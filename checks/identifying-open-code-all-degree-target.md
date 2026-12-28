# Arbitrarily large identifying-open-code examples for every maximum degree Δ≥4
Independent research proof; not peer-reviewed. Historical priority not established.

**Question addressed.** Chakraborty, Foucaud and Henning, *Identifying open codes in trees and 4-cycle-free graphs of given maximum degree*, Discrete Applied Mathematics 386 (2026), 319–333, [arXiv:2407.09692v2](https://arxiv.org/html/2407.09692v2), Remark 15 proposes an arbitrary-order family attaining the ratio (2Δ−3)/(2Δ−2) for Δ≥4. We give exact connected tree families at that ratio for every such Δ. The stronger question of whether the paper's universal upper ratio (2Δ−1)/(2Δ) is attained arbitrarily far in order remains open.

## Construction and proof
An identifying open code S is a set for which every open neighborhood has a nonempty and distinct intersection with S. Write γ_IOC for the minimum size.

Fix Δ≥4 and s≥2. A module consists of two copies of the reduced subdivided star T*_{Δ−1}. Each star has a center c, one short leaf u adjacent to it, and Δ−2 arms c−x_j−y_j. Within each module join its two short leaves by an edge. Between subsequent modules join the right center of the first to the left center of the next. The known finite pair from the cited §4/Figure 8 is the starting ingredient; using smaller stars gives each center one spare incidence for these connections. All modules are disjoint before their joining.

This is a tree on n=4(Δ−1)s vertices with maximum degree exactly Δ; in particular it has no four-cycles. Its exterior links touch only centers, not the other vertices.

**Lower bound.** Every long-arm support x_j belongs to every IO-code, since it is the unique neighbor of y_j. In any star, at most one member of the set consisting of c and its long leaves may be absent: if c is absent, each y_j is forced by nonempty code-neighborhood at x_j; if two different long leaves are absent while c is present, their supports have equal code-neighborhood {c}. If the partner short vertex u' is absent, then u must see c, forcing c, and any omitted y_j would give its support the same signature {c} as u. Thus the number of omissions among c and long leaves is bounded by the indicator that the partner short vertex is selected. Let b1,b2 be the selection indicators of the two shorts in a module. The number of omissions in that module is at most (2−b1−b2)+(b1+b2)=2. The argument remains valid after adding center-to-center edges. Hence γ_IOC≥n−2s.

**Upper bound.** Choose every center, long support and long leaf, and omit the two short vertices of each module. A short sees its own center alone, a long leaf its own support alone, a support its own center and long leaf, and a center at least two of its own supports and possibly an external center. These are nonempty and distinct; their physical vertex identities separate signatures within and across modules. This is an IO-code of size n−2s, so
$
\gamma^{IOC}(G)=n-2s=\frac{2\Delta-3}{2\Delta-2}n.
$
As s is arbitrary, the proposed ratio is attained at unbounded orders for each fixed Δ≥4.

## Reproducible finite controls
The following standalone JavaScript constructs the graphs, verifies the exact candidate code signatures, and tests all sets of size one below the claimed optimum after the forced supports for Δ=4,5 and s=2. Monotonicity of code validity under inclusion rules out smaller sets. The theorem itself proves all sizes and degrees without search.

```js
function make(D,s){
  const m=2*s,n=m*2*(D-1),A=Array.from({length:n},()=>[]);
  const force=new Set(),code=new Set(),w=2*(D-1);
  function edge(u,v){A[u].push(v);A[v].push(u)}
  for(let i=0;i<m;i++){
    const u=i*w,c=u+1;edge(u,c);code.add(c);
    for(let j=0;j<D-2;j++){let x=u+2+2*j,y=x+1;
      edge(c,x);edge(x,y);force.add(x);code.add(x);code.add(y)}
    if(i%2===1)edge(u-w,u);
    if(i%2===0&&i>0)edge((i-1)*w+1,c);
  }
  return {n,A,force,code};
}
function valid(A,S){
  const seen=new Set();
  for(const a of A){const sig=a.filter(x=>S.has(x)).sort((a,b)=>a-b).join(",");
    if(!sig||seen.has(sig))return false;seen.add(sig)}
  return true;
}
for(const D of [4,5,6,7,12])for(const s of [2,3,5]){
  const {n,A,force,code}=make(D,s);
  if(A.reduce((t,a)=>t+a.length,0)!==2*(n-1)||
    Math.max(...A.map(a=>a.length))!==D||code.size!==n-2*s||!valid(A,code))throw Error("construction");
  if(s===2&&D<=5){
    const free=Array.from({length:n},(_,i)=>i).filter(i=>!force.has(i));
    let tested=0,success=0;const S=new Set(force);
    function loop(pos,left){if(!left){tested++;if(valid(A,S))success++;return}
      for(let i=pos;i<=free.length-left;i++){S.add(free[i]);loop(i+1,left-1);S.delete(free[i])}}
    loop(0,code.size-force.size-1);if(success)throw Error("lower control");
    console.log({D,n,code:code.size,tested,success});
  }
}
```

Expected: Δ4 n24 optimum20, 4368 one-below candidates all fail; Δ5 n32 optimum28, 15504 fail. The result is an explicit arbitrarily-large construction resolving Remark 15's target, not a universal bound improvement or a claim of causal advantage over general direct solvers.
