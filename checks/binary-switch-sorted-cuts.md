# Simultaneous four-pixel switches under fixed row and column sums

Scope: complete binary tables with prescribed feasible integral row and column margins. This is an independently checked mathematical formulation and demonstration, not a claim of first publication, a camera experiment, or causal advantage of a retrieval model.

Let R and C be the margins and I,J specified two-element sets of row and column indices. Can one valid binary table contain one diagonal of the chosen rectangle, with the other valid table differing on exactly those four entries? Both orientations are possible together or neither is.

## Proof of the sorted test

Reserve one unit in each selected row and column, forbid the four rectangle cells in the remaining table, and retain unit capacity elsewhere. A feasible integral residual transportation flow is equivalent to an interchange, by adding either of the two diagonal pairs. Negative residual margins mean infeasibility.

For a subset S of rows, write k=|S|, m=|S∩I|. The cut slack after reservation, minimized over the choice of source-side columns, is

    sum over j not in J of min(C[j],k)
    + sum over j in J of min(C[j]-[m=0], k-[m=2])
    - sum over i in S of R[i] - [m=1].

This follows by expanding the source-row/sink-column cut with the four forbidden cells; both selected column residual margins decrease by 1, the selected columns have k-m available edges from S, and selected rows lower the source-side row demand by m. The displayed form uses min(C[j]-1,k-m)+m/2 for each selected column, simplifying separately for m=0,1,2. The same minimum remains valid if a selected residual margin is negative, via the corresponding singleton or empty-set cut. The flow is feasible iff all slacks are nonnegative.

For fixed k,m, minimize over S by selecting the m largest margins among I and the k-m largest margins outside I. Thus two sorted lists and their prefix sums suffice; no exponential enumeration of row subsets is necessary. Arithmetic cost per given rectangle is O(n log n + np) for n rows and p columns. Ordinary max flow remains a strong exact baseline, not superseded generally.

A 3×3 obstruction: R=C=(1,1,2), first two rows and columns. Each of the four entries can individually flip in some valid table, but no simultaneous two-by-two interchange is possible. Exact gap -1.

## Reproduction

The following JavaScript is standalone, uses no network or third-party code, and compares the sorted formula to literal feasible binary matrices on 3×3, 3×4, and 4×4 sizes. Save as a .js file and run with Node.js.

```javascript
// Standalone check of a four-cell interchange in a complete binary table.
function pairs(n){let out=[]; for(let i=0;i<n;i++) for(let j=i+1;j<n;j++) out.push([i,j]);return out}
function sortedGap(R,C,I,J){
 const rows=I.map(i=>R[i]).sort((a,b)=>b-a);
 const others=R.filter((_,i)=>!I.includes(i)).sort((a,b)=>b-a);
 let min=Infinity,p=0;
 for(let t=0;t<=others.length;t++){
  for(let m=0;m<=2;m++){
   const k=t+m; let z=-p-rows.slice(0,m).reduce((a,b)=>a+b,0)-(m===1?1:0);
   for(let j=0;j<C.length;j++) z+=Math.min(C[j]-(J.includes(j)&&m===0?1:0),k-(J.includes(j)&&m===2?1:0));
   min=Math.min(min,z);
  }
  p+=others[t]||0;
 }
 return min;
}
// This direct control enumerates feasible matrices and checks actual simultaneous switch pairs.
function literal(n,m){
 const fibers=new Map();let count=0;
 for(let x=0;x<2**(n*m);x++){
  const R=Array(n).fill(0),C=Array(m).fill(0);
  for(let i=0;i<n;i++)for(let j=0;j<m;j++)if(x&(1<<(i*m+j))){R[i]++;C[j]++;}
  const k=R.join(',')+';'+C.join(',');if(!fibers.has(k))fibers.set(k,{R,C,X:[]});fibers.get(k).X.push(x);
 }
 for(const {R,C,X} of fibers.values())for(const I of pairs(n))for(const J of pairs(m)){
  const [i,h]=I,[j,k]=J,A=(1<<(i*m+j))|(1<<(h*m+k)),B=(1<<(i*m+k))|(1<<(h*m+j));
  const control=X.some(x=>(x&(A|B))===A||(x&(A|B))===B);
  if((sortedGap(R,C,I,J)>=0)!==control)throw Error('mismatch');
  count++;
 }
 return count;
}
const counts=[[3,3],[3,4],[4,4]].map(([n,m])=>literal(n,m));
if(counts.reduce((a,b)=>a+b,0)!==617580)throw Error('case count');
if(sortedGap([1,1,2],[1,1,2],[0,1],[0,1])!==-1)throw Error('negative control');
console.log(JSON.stringify({counts,total:counts.reduce((a,b)=>a+b,0),negativeGap:-1}));

```

Verified output: counts 2,952; 33,408; 581,220, total 617,580; negative control -1. A separate independent exact max-flow check on all 20,384 rectangles of the 26 uppercase 8×8 bitmap glyphs agreed with the formula. The glyph source is [Daniel Hepper's public-domain font8x8_basic.h (pinned version)](https://github.com/dhepper/font8x8/blob/8e279d2d864e79128e96188a6b9526cfa3fbfef9/font8x8_basic.h), not physical image-sensor data.

## Related work and limits

- H. J. Ryser, [Combinatorial Properties of Matrices of Zeros and Ones](https://doi.org/10.4153/CJM-1957-044-3), 1957: interchange connectivity with fixed margins.
- F. Rapallo and R. Yoshida, [Markov bases and subbases for bounded contingency tables](https://arxiv.org/abs/0905.4841), 2009/2010: bounded-table moves and connectivity.
- Classical transportation integrality and max-flow/min-cut.

The local sorted cut specialization is useful for recognizing jointly switchable pixels from projections alone. These results do not handle general forbidden cells, arbitrary capacities, or a physical detector without further assumptions. This note does not claim historical firstness. It was prepared with AI-assisted research and separately replayed computational checks.
