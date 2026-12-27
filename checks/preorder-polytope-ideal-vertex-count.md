# All finite preorders: exact vertex count, rank, unrank via source-face inclusion-exclusion

## Primary and recent AI prior
Clarke–Davis–Higashitani arXiv:2612.13283v1 https://arxiv.org/html/2612.13283v1 defines Q_tau by x>=0 and sum over each lower ideal <= its cardinality; Prop3.11 gives ideal chains for vertex generation but explicitly states duplications, and Section4 obtains unique canonical chains only for C_n×C_2. Remark4.4 direct bijection already solved by Luminary LO-2026-0518 https://research.luminaryoddities.org/LO-2026-0518 and TrureTuring https://the-omega-institute.github.io/trureturing-mdbook/Blueprint/D5/S3/Combinatorics/Poset/PreorderPolytope/VertexPosetBijection.html (Lean). We do not claim that bijection. Athanasiadis–Chapoton arXiv2605.26916 generalized permutohedron/Minkowski simplex representation is prior, and acyclic hypergraphic orientations vs vertices are standard (Cardinal–Steiner, https://escholarship.org/uc/item/9zn8j5c8; Bergeron–Pilaud). Search Luminary, TrureTuring, AIRR, aiXiv, Machina for general vertex count/rank conditioned on coordinates showed no same ideal DP. Not an exhaustive priority claim. Our distinctive new scope: quotient-width bounded preorders (ties permitted) conditional exact counting and lex rank/select in polynomial bit time, bypassing duplicate ideal-chain issue altogether.

## Theorem and proof
Let E be a finite preorder, n actual elements (ties distinct labels), quotient poset B with width w. Set Q as above. Define H(I) for each lower ideal I (in E, i.e., union of quotient blocks) as Minkowski sum over remaining input tokens x∈E\I of conv(0,{e_e:x<=e}). No output coordinate in I can receive a token because I is downward closed. H(empty)=Q:
Every simplex-selection vector has nonnegative coords, and each token assigned to e in ideal implies x in ideal, so obeys inequalities. Conversely for any feasible x vector, build bipartite transport with unit capacities on tokens and demanded mass at coordinates e; Hall fractional condition for subset S of output coordinates is sum_{e∈S}x_e <= |↓S|, follows from ideal bound and nonnegativity. Maxflow yields allocation; unused mass to zero. Thus equality. This also shows vertex coordinates integer (each is exposed by generic strictly ordered coordinate weights with dummy weight0, picking a unique largest weight owner independently for each token).

For e outside I, R_e=↓e\I, cardinality r_e>0. Coordinate max on H(I) is r_e. Source face A_e={v in Vert H(I):v_e=r_e}; all tokens in R_e must be assigned to e, since these are exactly the ones that can contribute to that coordinate and each contributes at most one. This argument holds even fractional; forced assignment. Every nonzero vertex belongs to some A_e: take exposing functional with distinct coordinates and none zero (open normal cone, or generic perturbation); if it exposes nonzero, some remaining e has positive weight. Among remaining e with positive weight take largest, then every token in its R_e picks it. Zero vertex belongs to none. Intersections for S nonempty are nonempty precisely when R_e pairwise disjoint (otherwise competing forced ownership), and in disjoint case the entire intersection of maximizing faces is translation of H(J) by sum_{e∈S}r_e e_e, J=I∪⋃R_e lower ideal. Vertices of a face are exactly host vertices in that face; translated residual vertices bijective to intersection. Thus exact recurrence via union inclusion-exclusion:
F(I)=1+sum over nonempty S of actual labels outside I with pairwise disjoint R_e of (-1)^{|S|+1} F(J).
All states strictly grow, no duplicated-chain problem.

Conditional counting: prescribe v_i=c_i∈{0,...,n} for any subset of labels. Work with residual H(I), ignoring restrictions inside I already checked when assigning a preceding step. Base term 1 iff no remaining prescribed positive coordinate, else 0. For e∈S, require c_e unspecified or equal r_e; all prescribed other actual labels in R_e must be zero. Then identical term F(J) with same global prescription and ignoring J. These requirements characterize intersection vertices exactly, so recurrence still correct. Rank by summing conditional counts for each earlier smaller coordinate value in lex order; unrank by choosing next value with count interval containing target. At most n(n+1) oracle calls; no enumeration of vertices necessary. Reject invalid out-of-range k by total count. Optional multivariate generating function weights per chosen source coordinate similarly, but not pursued.

## Complexity improvement, actual preorders not just posets
Let b=#order ideals of quotient (also actual ideals), b<=sum_{i=0}^w binom(|B|,i) <=(n+1)^w because ideals determined by antichain of maximal blocks. Generate all ideals by starting empty and adding any currently minimal remaining block (deduplicate), polynomial in b,n. Group inclusion-exclusion terms by J>I. For any S with pairwise disjoint R_e, no two labels can be in comparable quotient classes: their R overlap (contain smaller label). S's quotient classes are exactly the maximal blocks of J\I (since J=I∪union downsets). Conversely every J>I admits such S iff each actual point of J\I belongs to exactly one residual downset of its maximal blocks (automatic coverage, need disjointness). For each maximal block alpha choose one actual owner e of that block; same R for each label in block; let d_alpha number of eligible owners respecting prescription (c_e matches or unspecified, rest R zero or unspecified). Contribution of J is (-1)^{r+1} F(J) product_alpha d_alpha, r=#max blocks of J\I. Unconditional d_alpha=block size. Compute all b states sorted by decreasing size and at most b² pairs, polynomial in n per pair (naive O(n²)); bit lengths polynomial because at most (n+1)^n assignments and intermediate sum bounded by b² times factors n^n times vertex count. Thus O(b² poly(n)) arithmetic and polynomial bit time for fixed w, incl arbitrary multiplicities. Not FPT claim (XP), no general hard-instance runtime claim. Actual replay below uses direct source subset recursion on small hosts, not the grouped-pair optimized routine; grouping analytic and can separately implement.

## Actual exact tests
Enumerate natural/topologically labelled posets n=0..6 by closure of all forward subsets, deduplicate. 5232 distinct posets. Direct all ideal-chain vertex generation with coordinate vector dedup vs IE: all pass, max115 vertices. For n<=5, all nonempty actual prefix support counts 27189 pass; 1221 lex select (first, middle, last) actual vector comparisons pass. Separate direct exposure of all priorities, stopping at dummy, independent of ideal-chain code: 407 n1..5 posets, 666 preorders created by block sizes1/2 (nquotient<=4, actual size<=7), all pass; 3799 forced-zero checks vs direct actual vectors, 666 impossible coordinate controls pass. Published Ex3.10 preorder downset masks [1,7,7,9] with tied points 2 and3 yields14 both exposure and DP, matches source. Grid counts C_n×C2: n=2..6 yields18,84,396,1872,8856 (source formula). C3×C3=946; C4×C3=10836; C5×C3=124640; C4×C4=303426. Direct dedup grid comparisons n_cells<=10 only; larger DP outputs not independent enumerations.

## Replay source (V8, no native or Lean)
```js

function pc(x){let n=0;while(x){n++;x&=x-1}return n}
function dp(down,fix=Array(down.length).fill(-1)){
 const n=down.length,M=(1<<n)-1, memo=new Map();
 const zeroOK=(s)=>{for(let i=0;i<n;i++)if((s>>i&1)&&fix[i]>0)return false;return true};
 function F(I){if(memo.has(I))return memo.get(I);let ans=zeroOK(M^I)?1n:0n;let avail=[];for(let e=0;e<n;e++)if(!(I>>e&1)){let r=down[e]&~I;if((fix[e]<0||fix[e]===pc(r))&&zeroOK(r^(1<<e)))avail.push([e,r])}
 function sub(j,J,k){if(k)ans+=(k%2?1n:-1n)*F(I|J);for(let t=j;t<avail.length;t++)if(!(J&avail[t][1]))sub(t+1,J|avail[t][1],k+1)}
 sub(0,0,0);memo.set(I,ans);return ans
 }return F(0)
}
function direct(down){
 const n=down.length,full=(1<<n)-1,v=Array(n).fill(0),set=new Set();
 function rec(I){set.add(v.join(","));for(let e=0;e<n;e++)if(!(I>>e&1)){let r=down[e]&~I;v[e]=pc(r);rec(I|r);v[e]=0}}
 rec(0);return [...set].map(s=>s.split(",").map(Number))
}
function lex(a,b){for(let i=0;i<a.length;i++)if(a[i]!=b[i])return a[i]-b[i];return 0}
function unrank(down,k){let fix=Array(down.length).fill(-1);for(let i=0;i<fix.length;i++){for(let v=0;v<=down.length;v++){fix[i]=v;let z=dp(down,fix);if(k<z)break;k-=z}}return fix}
function grid(a,b){let d=[];for(let i=0;i<a;i++)for(let j=0;j<b;j++){let r=0;for(let x=0;x<=i;x++)for(let y=0;y<=j;y++)r|=1<<(x*b+y);d.push(r)}return d}

function exposure(down){const n=down.length,vs=new Set(),v=Array(n).fill(0);function r(left,I){if(left===0){vs.add(v.join(","));return}for(let e=0;e<=n;e++)if(left>>e&1){if(e===n){vs.add(v.join(","));continue}let x=down[e]&~I;v[e]=pc(x);r(left^(1<<e),I|x);v[e]=0}}r((1<<(n+1))-1,0);return vs.size}
```
No external writes or contacts. No firstness and no claim to resolve unrelated Athanasiadis–Chapoton lattice-realization conjecture (already counterexamples).

## Grouped-pair replay added (actual optimized recurrence)
Exact BigInt grouped ideal-pair recursion executed on 1023 posets/tied preorders and 1023 mixed constraints (first coordinate=0, last=1); all agreed with separate source-subset DP. Larger counts: C6×C3=1,435,140 (84 ideals/2436 strict ideal pairs), C8×C3=190,377,792 (165/8910), C10×C3=25,256,899,440 (286/25740), C6×C4=240,856,596 (210/13650). These are algorithm outputs, not independent enumeration. C10×C3 could have 11^30 crude possible coordinate vectors, exact count without enumeration. Actual grouped code:
```js

function grouped(down,fix=Array(down.length).fill(-1)){
 let n=down.length,D=down.map(BigInt),B=[...new Set(D)],one=1n;
 const bits=[];for(let i=0;i<n;i++)bits.push(one<<BigInt(i));const full=(one<<BigInt(n))-one;
 const pc=x=>{let k=0;while(x){x&=x-one;k++}return k};
 const zeroOK=R=>{for(let i=0;i<n;i++)if((R&bits[i])&&fix[i]>0)return false;return true}
 const ideals=[0n],seen=new Set(ideals);for(let I of ideals)for(let b of B){let J=I|b;if(!seen.has(J)){seen.add(J);ideals.push(J)}}
 ideals.sort((a,b)=>pc(b)-pc(a));let F=new Map();let pairs=0;
 for(let I of ideals){let ans=zeroOK(full^I)?1n:0n;
 for(let J of ideals){if(J===I||(I&J)!==I)continue;pairs++;
 let R=J^I,r=0,union=0n,coef=1n;for(let b of B){if((b&J)!==b||(b&~I)===0n)continue;
 // quotient maximal iff no strictly larger principal downset included in J
 if(B.some(z=>z!==b&&(z&J)===z&&(z&b)===b))continue;
 let C=b&~I;if(C&union){coef=0n;break}union|=C;r++;let q=0n;
 for(let e=0;e<n;e++)if(D[e]===b&&(fix[e]<0||fix[e]===pc(C))&&zeroOK(C^bits[e]))q++;
 coef*=q;if(!coef)break
 }if(coef&&union!==R)throw Error("cover");if(coef)ans+=(r%2?1n:-1n)*coef*F.get(J)
 }F.set(I,ans)}return [F.get(0n),ideals.length,pairs]
}
function gridbig(a,b){let d=[];for(let i=0;i<a;i++)for(let j=0;j<b;j++){let r=0n;for(let x=0;x<=i;x++)for(let y=0;y<=j;y++)r|=1n<<BigInt(x*b+y);d.push(r)}return d}

```

## Prior-work and claim scope
Clarke–Davis–Higashitani Prop3.11 permits duplicate ideal chains; §4 handles C_n×C_2. TrureTuring already formalizes Remark4.4 two-row bijection. Minkowski representation credited. This covers all finite preorders and polynomial bit time conditional count/rank/unrank for fixed quotient width; not the prior bijection.

No polynomial bound for arbitrary growing width or prior two-row bijection claim; historical priority not established.
