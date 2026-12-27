# Stochastic range comparison under even symmetric-core tree shifts

**Scope:** Standard tree walks within the stated even-symmetric shift and skeleton hypotheses; arbitrary trees and graphs unresolved.

**Prior-work review (27 December 2026):** Berger–Ji–Metz standard spider and lazy all-tree results, Zhu expectation result, Csikvári–Lin LS-switch on absolute hom counts are prior. Range-width difference under scoped shift is extension; not full conjecture. Primary source: https://arxiv.org/pdf/1808.04261.

# Standard tree-indexed random walk range: even symmetric-core shift and ≤3 odd skeleton edges

## Scope and prior
BHM stochastic range conjecture: for every connected bipartite graph on n vertices, uniform standard integer height function (adjacent labels differ exactly1, root0) has range R=max−min stochastically dominated by path P_n. Yinfeng Zhu, arXiv:2609.19728 §1, https://arxiv.org/pdf/2609.19728, proves expectation only and explicitly leaves distributional stronger problem. Earlier A. Berger, C. Ji, E. Metz, On Distribution of Range for Tree-Indexed Random Walks, EJC 81 (2019), 256–264, https://arxiv.org/pdf/1808.04261, proves standard stochastic domination for spiders and lazy stochastic domination all trees. Their Remark after Corollary8 notes full center unimodality fails for general standard rooted trees; they use target-width monotone differences on spiders. Our extension uses parity-restricted width monotonicity and even-distance core transformations, not full arbitrary-tree or graph conjecture.

Strong prior P. Csikvári and Z. Lin, Homomorphisms of Trees into a Path, https://csikvarip.web.elte.hu/tree_hom2_V3.pdf, §4 Definition4.9 LS-switch and Lemma4.10: same symmetric core with even marked-vertex distance, general rooted-subtree attachments, proves increase in absolute target-path hom counts (and parity-split counts within their applicable assumptions); parity correlation also prior. Related Graph Homomorphisms Between Trees, EJC 21(4) P4.9, even KC transformations. Our new quantity is first difference in target width of the *change* in counts (i.e. actual range distribution), not absolute hom count. The two-attachment LS subcase is old as a graph transformation. Search standard arXiv/web, aiXiv, AIRR, EvidencePress, Machina Mathematica, Zenodo, TrureTuring, Hexagon/ProbXiv yielded no direct range-order result for this scope. No world-first claim. Note prior general LS-switch ratio inequality unavailable for even target path sizes, explicit Remark4.4 counterexample; we do not claim full four-attachment LS stochastic order.

## Lemma: parity-restricted rooted counts and width monotonicity
For rooted tree T and k≥0 let F_k(i) be number of height labelings into [0,k]∩Z with root label i, each edge diff1, and set to zero outside. Then F_k(i)=F_k(k−i) by reflection; F_(k+1)(i)≥F_k(i) by inclusion. For any integers 0≤i<j≤k with i≡j mod2 and i+j≤k,
0 ≤ F_k(j)−F_k(i) ≤ F_(k+1)(j)−F_(k+1)(i).
This is stronger than just parity-unimodality. (For i<0, j in interval, same inequality follows immediately by F_k(i)=F_(k+1)(i)=0 and monotone inclusion.) Reflection gives analogous magnitude when i+j≥k, after embedding [0,k] as [1,k+1].

Proof by induction on size T, simultaneously for all k. Singleton trivial. Root with at least two child branches: each branch plus root forms smaller rooted tree; their F multiply as labelings independent given root label. Difference product identity
∏_a x_a−∏_a y_a = Σ_a (x_a−y_a) ∏_{b<a}x_b ∏_{b>a}y_b
for x_a=F_branch(j), y_a=F_branch(i). By induction differences nonnegative and nondecreasing in k, individual counts also nonnegative and nondecreasing, giving both inequalities.

Root with exactly one child and remaining rooted T0: F_k(i)=f_k(i−1)+f_k(i+1) with f counts of T0. If i+j=k, reflection gives zero; width k+1 has nonnegative difference once unimodality established. If i+j≤k−2, both neighbor pairs (i−1,j−1) and (i+1,j+1) same parity and sum≤k; if i−1<0 use outside case, and j+1≤k. Induction directly yields both inequalities. Remaining i+j=k−1: to prove positivity, cross-pair
F_k(j)−F_k(i) = [f_k(j+1)−f_k(i−1)] + [f_k(j−1)−f_k(i+1)].
Both same parity, sum=k−1, ordered endpoints (second gap may be zero), so induction. To prove width monotonicity, use uncrossed pairing:
[f_k(j−1)−f_k(i−1)] + [f_k(j+1)−f_k(i+1)].
First difference ≤ corresponding at width k+1 by induction. Second ≤0 at k by reflecting to same-parity pair on left (sum after reflection≤k); at k+1 it is exactly0 by reflection since original indices sum k+1. Thus width monotonicity. For i+j=k positivity exact equality already; at k+1 nonnegative by above induction proof for fixed width (or apply positivity case separately first). This completes induction. Pair reflection may flip both parity for odd k but same-parity condition maintained.

## Main symmetric core theorem
Let R be any finite tree with automorphism exchanging marked vertices u,v, and dist_R(u,v) even positive. Let A,B arbitrary rooted trees. Split T formed by attaching A root at u and B root at v. Merged T′ formed by attaching both at u, all other vertices/edges of core and attached trees unchanged. Same number n of vertices. Then for standard uniform rooted height functions, R(T′) is stochastically dominated by R(T); i.e. merged tree range is smaller. Core path of even length is usual even-KC transformation.

Proof: let K_k(i,j) count core homs to integer interval [0,k] with endpoints i,j. K symmetric by automorphism, zero if i,j unequal parity (even marked distance), and nondecreasing under interval embeddings [0,k]→[0,k+1] (identity or global +1). Let H_k(T) count unrooted homs to [0,k]. Then
D_k := H_k(T′)−H_k(T)
=Σ_{0≤i<j≤k} K_k(i,j)(A_k(i)−A_k(j))(B_k(i)−B_k(j)).
Diagonal cancels; pair symmetric expanded identity. Nonzero K only same parity; all differences have same sign depending which endpoint closer to center (via lemma/reflection). Thus D_k≥0. More importantly D_(k+1)≥D_k: map each left pair i+j≤k to itself in larger interval; magnitude of both differences nondecreasing by lemma, K nondecreasing by inclusion. Map right pair i+j>k to (i+1,j+1); reflect original and new intervals, lemma now compares unchanged reflected pair (k−j,k−i) and K via translation. Images disjoint because left pair sums≤k vs right pair sums≥k+3; injective. Every other summand at larger width nonnegative. Thus inequality.

For any rooted standard height function with range r, shifting it into [0,k] has (k−r+1)_+ choices, and conversely subtract root label to recover unique rooted one. Consequently H_k(T)−H_(k−1)(T) counts rooted functions of range≤k (take H_−1=0). All trees on n vertices have 2^(n−1) rooted functions because independent signs along each edge away from root. Therefore D_k−D_(k−1)≥0 gives stated CDF comparison. Width0 trivial unless singleton.

## Full tail for broad new family
Suppress degree2 vertices to skeleton; each skeleton edge has positive integer length (# original edges along segment). If at most three skeleton edges have odd length, standard BHM stochastic domination by P_n holds. In particular every tree obtained by replacing each edge of arbitrary tree by even-length path is included (arbitrarily many branching vertices, not just spiders).

Proof: tree with ≥2 branch vertices has branch-core tree on branch vertices, connection by skeleton paths; at least two terminal branch vertices, each incident to at least two pendant arms (since original degree≥3, exactly one arm toward another branch). Pendant arms at distinct branches disjoint. If both/all terminal branches had every pendant arm odd, at least four odd skeleton edges, contradiction. Thus select terminal branch with at least one even pendant arm (bridge from branch to leaf) and another pendant arm (B). Regard current tree as merged version, splitting B by reattaching it to endpoint of even arm makes concatenated longer arm (a+b) and decreases leaf count by1; main lemma says range increases stochastically. Odd skeleton count cannot increase: even a plus b gives parity b; if branch degree drops to2 then concatenating its remaining two paths replaces either two odd by even (decreases2), one odd+one even by odd (unchanged), or two even by even. All unrelated paths unchanged. Repeat since leaf count finite until at most one branch vertex (spider) or path. Spiders already covered by Berger–Ji–Metz 2019 standard case, so transitivity yields path dominance. This is sufficient class only, not necessary; no all-tree claim. Bipartition sizes preserved by even shifts, so general transformation to path not possible without further ingredients if unbalanced.

## Sharp negative control for odd KC
Smallest odd bare-path failure within both attachment sizes≥2: n=6, A root attached leaf (code (())), B root attached star center with two further leaves (code ((()()))), bridge length1. Split tree spider arms (3,1,1), merged tree double-star with two leaves at each center. For range≤2, split bipartition sizes2/4 gives rooted count 2^2+2^4−2=18, merged sizes3/3 gives 2^3+2^3−2=14. Denominator 2^5=32, so merging DECREASES low-range probability contrary to even shift. Formula range≤2 follows hom counts into [0,2] target K1,2 equals 2^a+2^b, subtract target [0,1] count2. Exhaustive finite rooted type check finds no odd bridge failure at n<6 in this scope. This is not a counterexample to BHM; both trees still dominated by path.

## Exact controls
Generate all rooted unlabeled trees up to12 using sorted multisets; compute counts monomial tree recursion. 7,813 rooted trees, 546,840 exact parity/width comparisons. Even bare-path shifts all pairs total size≤12, attachment sizes≥2 and≤8, 2,705 configurations and 33,262 width checks; all pass. Odd bridge negative control found first n6. Independently enumerate actual ±1 edge signs for three explicit multi-branch skeleton-subdivision trees (n11 all even, n8 and n12 three odd) and symmetric non-path core example, actual range histograms satisfy stated CDF order. No floating arithmetic (counts below exact JS integer bound here).

Actual output:
{"rooted":7813,"lemma":546840,"even":33262,"evenPairs":2705,"odd":68933,"firstOdd":{"n":6,"a":"(())","b":"((()()))","l":1,"k":2,"prev":0,"v":-4},"tests":[{"n":11,"h":[0,2,92,310,382,140,98,0,0,0,0],"p":[0,2,92,276,298,178,110,40,22,4,2]},{"n":8,"h":[0,2,36,44,46,0,0,0],"p":[0,2,28,48,28,16,4,2]},{"n":12,"h":[0,2,156,604,612,502,88,84,0,0,0,0],"p":[0,2,124,500,564,432,220,132,44,24,4,2]},{"symmetricCore":true,"h":[0,2,92,386,408,136,0,0,0,0,0],"p":[0,2,92,378,360,144,48,0,0,0,0]}]}

```javascript
function run(){
const K=12;let by=[[],[{s:"()",f:Array.from({length:K+1},(_,k)=>Array(k+1).fill(1))}]];let rooted=1,lemma=0;
for(let n=2;n<=12;n++){let all=by.slice(1).flat().sort((a,b)=>a.s.localeCompare(b.s)),L=[];function rec(rem,k,cs){if(!rem){let s="("+cs.map(c=>c.s).join("")+")",f=Array.from({length:K+1},(_,k)=>Array.from({length:k+1},(_,i)=>cs.reduce((v,c)=>v*((c.f[k][i-1]??0)+(c.f[k][i+1]??0)),1)));L.push({s,f});return}for(let i=k;i<all.length;i++){let c=all[i],l=c.s.length/2;if(l<=rem)rec(rem-l,i,[...cs,c])}}rec(n-1,0,[]);for(let {s,f} of L)for(let k=1;k<K;k++)for(let i=0;i<=k;i++)for(let j=i+2;j<=k&&i+j<=k;j+=2){lemma++;let delta=f[k][j]-f[k][i];if(delta<0||f[k+1][j]-f[k+1][i]<delta)throw Error('lemma '+s)}rooted+=L.length;by.push(L)}
function shift(a,b,l,k){let x=b.f[k].slice(),o=Array(k+1).fill(1);for(let s=0;s<l;s++){x=x.map((_,i)=>(x[i-1]??0)+(x[i+1]??0));o=o.map((_,i)=>(o[i-1]??0)+(o[i+1]??0))}return a.f[k].reduce((sum,v,i)=>sum+v*(b.f[k][i]*o[i]-x[i]),0)}
let even=0,evenPairs=0,odd=0,firstOdd=null;for(let n=4;n<=12;n++)for(let a=2;a<=8;a++)for(let b=2;b<=8;b++){let l=n-a-b+1;if(l<1)continue;for(let A of by[a])for(let B of by[b]){let prev=0;if(l%2===0)evenPairs++;for(let k=0;k<=n;k++){let v=shift(A,B,l,k);if(l%2===0){even++;if(v<prev)throw Error('even')}else{odd++;if(v<prev&&!firstOdd)firstOdd={n,a:A.s,b:B.s,l,k,prev,v}}prev=v}}}
function hist(edges){let n=edges.length+1,adj=Array.from({length:n},()=>[]);for(let [u,v] of edges){adj[u].push(v);adj[v].push(u)}let queue=[0],pa=[-1];for(let i=0;i<queue.length;i++)for(let v of adj[queue[i]])if(v!==pa[queue[i]]){pa[v]=queue[i];queue.push(v)}if(queue.length!==n)throw Error('not tree');let out=Array(n).fill(0);for(let m=0;m<2**(n-1);m++){let h=Array(n).fill(0),lo=0,hi=0;for(let i=1;i<n;i++){let v=queue[i];h[v]=h[pa[v]]+(m>>(i-1)&1?1:-1);lo=Math.min(lo,h[v]);hi=Math.max(hi,h[v])}out[hi-lo]++}return out}
function le(a,b){let A=0,B=0;for(let k=0;k<a.length;k++){A+=a[k];B+=b[k];if(A<B)throw Error('CDF')}}
function subdiv(E,L){let next=E.length+1,out=[];for(let i=0;i<E.length;i++){let [u,v]=E[i],l=L[i];for(let j=1;j<l;j++){out.push([u,next]);u=next++}out.push([u,v])}return out}
let tests=[];
for(let [E,L] of [[[[0,1],[0,2],[0,3],[1,4],[1,5]],[2,2,2,2,2]],[[[0,1],[0,2],[0,3],[1,4],[1,5]],[1,1,1,2,2]],[[[0,1],[1,2],[0,3],[0,4],[1,5],[2,6],[2,7]],[2,2,1,1,1,2,2]]]){let F=subdiv(E,L),n=F.length+1,P=Array.from({length:n-1},(_,i)=>[i,i+1]);let h=hist(F),p=hist(P);le(h,p);tests.push({n,h,p})}
let core=[[0,1],[1,2],[0,3],[2,4],[1,5]], A=[[0,6],[6,7],[6,8]],B=[[2,9],[9,10]],M=B.map(([u,v])=>[u===2?0:u,v]);let h=hist([...core,...A,...M]),p=hist([...core,...A,...B]);le(h,p);tests.push({symmetricCore:true,h,p});
return {rooted,lemma,even,evenPairs,odd,firstOdd,tests}
}

console.log(run());
```
 Independent finite controls are scoped as described; no peer review or priority claim.
