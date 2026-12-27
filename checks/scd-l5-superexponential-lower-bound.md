# Dorward's superexponential SCD conjecture for L(5,n) via disjoint strip peeling



## Primary sources and status
Robert Dorward, "On the number of symmetric chain decompositions of the minuscule lattices L(m,n) and M(n)", arXiv:2606.15891v1 (14 June 2026), https://arxiv.org/html/2606.15891v1. Conjecture 1.2: for every fixed m>1 and every fixed integer K, #SCD(L(m,n))/K^n→∞. Dorward proves m=2 via factorial formula; not m=5. Question 7.1 asks more precise asymptotic rates, Question 7.4 asks structural construction. Here m=5 only, stronger quantitative lower bound. No assertions for m=3,4,6, general m or M(n). Tomon arXiv 2024 "The number of symmetric chain decompositions" gives hypergrid and Boolean lattice asymptotics, not these weakly ordered tuples. 
Xiangdong Wen, "A Symmetric Chain Decomposition of L(5,n)", peer-reviewed Enumerative Combinatorics and Applications 4:1 (2024) Article S2R5, DOI 10.54550/ECA2024V4S1R5, https://ecajournal.haifa.ac.il/Volume2024/ECA2024_S2A5.pdf pp.2,6,7; final preprint https://arxiv.org/html/2212.02700v4. His C1 through C9 parallel chains partition L(5,n), and each fixed-parameter block can be converted into saturated symmetric chains; global partition verified via generating-function identity in §4, using Wolfram program. The present proof relies on that published partition theorem, not a re-proof of all nine families. The C1 local alternative choices, rank and disjointness inside C1 are independently checked below. His §3 describes perimeter peeling with up to two border options, so the local technique is due to Wen. New contribution relative to these sources: quantitative lower bound counting many simultaneous independent alternatives with verified available end-strip lengths (the paper does not give a growth estimate). Searches for Dorward conjecture + m5 + lower bound, Wen and superexponential, SCD growth on AIRR, EvidencePress, aiXiv, Zenodo, Luminary, TrureTuring found no matching growth proof. No worldwide priority claim.

## Theorem
Let N=floor((n−2)/2), and define
    E_n = sum_{k=1}^{floor(N/3)} k * binom(N−3k+2,2)  (empty sum if N<3).
Then for every n>=2,
    #SCD(L(5,n)) >= 2^{E_n}.
Moreover E_n=(1/3456+o(1))n^4 as n→∞. Thus Dorward Conj.1.2 holds for m=5, and the stronger statement
    log_2 #SCD(L(5,n)) >= (1/3456+o(1)) n^4
is proved. Since n^4 dominates n and K^n=2^{n log_2 K}, the required ratio diverges for every fixed K>=1. This is a one-sided lower bound, not exact asymptotic or count; generic upper from choosing at most 5 successors per tuple is 5^{binom(n+5,5)} (actually allow no successor, 6^{binom(n+5,5)} safely), so log upper O(n^5); gap remains. m=5 existence is known Wen, not newly proved.

## 1. Source Table C1 explicit
Use ascending coordinates. For i,j,k nonnegative with 2+2i+2j+3k<=n, and p=0,...,k, let V_p be source C1 chain. Initial vertex
    (p,k,j+k,1+i+j+2k,1+i+2j+2k).
Then successively increase the indicated one coordinate by 1 until target (coordinates 1-based):
    (3, 1+i+j+k+p)
    (2, 1+i+j+k)
    (1, 1+i+k)
    (5, n−k+p)
    (4, n−k)
    (3, n−j−k)
    (2, n−1−i−j−2k)
    (1, n−1−i−2j−2k).
All target runs nonnegative by original inequality. End vertex
    (n−1−i−2j−2k,n−1−i−j−2k,n−j−k,n−k,n−k+p).
Let S=2+2i+4j+6k. Start rank S+p, end rank 5n−S−k+p, common number L of steps =5n−2S−k =5n−4−4i−8j−13k. Vertices are V_p[t] for t=0..L. Ranks S+p+t. By Wen's published partition, all these chains are disjoint, distinct triples (i,j,k) and other C-family blocks disjoint, and union over families is L(5,n). We use only this as an external theorem; also independently verify finite C1 data.

For our selected blocks impose k>=1, i>=k, 2+2i+2j+4k<=n. These imply original parameter condition. The first segment has length 1+i+p >= k+1, independent lower bound. Hence for every 0<=t<=k, V_{p+1}[t] is exactly V_p[t]+e_1 (all remaining coordinates identical); horizontal adjacency of a cover in L(5,n). The last segment length is n−2−2i−2j−3k >=k, independent of p. Thus for every L−k<=t<=L, V_{p+1}[t]=V_p[t]+e_5 (with reversely indexed last segment). L>=k by these segment lengths (first and last disjoint). No claim of horizontal comparability at intermediate row values: e.g., n20,i1,j1,k4 and p0→p1 row3 differ in three coordinates (8 failures at row 3,4,5,16,17,18,19,20). This is why treating the entire block as an actual Cartesian grid would be invalid. Only the two strips are needed.

## 2. Independent symmetric-chain choices by endpoint peeling
At any stage keep rectangular index set p=l,...,h and t=a,...,b. Initially l=0,h=k,a=0,b=L. The unique minimum-rank node has indices (l,a), maximum rank (h,b) (not claiming all pairs are comparable). Their ranks sum to 5n because 2S+k+L=5n. For t along a fixed p, each vertical consecutive pair is an actual cover. When h>l, a<=k−1 and L−b<=k−1 because at most k−1 prior removals happened. Thus horizontal adjacency at row a and row b is guaranteed by strips, and b>a (at least L−k+1 vertical steps).
Two options:
- vertical-first: chain V_l[a],...,V_l[b], V_{l+1}[b],...,V_h[b]. Remove first column and final row; keep p=l+1..h,t=a..b−1.
- horizontal-first: chain V_l[a],V_{l+1}[a],...,V_h[a],V_h[a+1],...,V_h[b]. Remove first row and last column; keep p=l..h−1,t=a+1..b.
Every chain is saturated by actual cover relations and symmetric by common extrema rank sum. New extrema ranks change +1 and −1, preserving rank symmetry. Each removal strips precisely disjoint used nodes. After k iterations only one p remains; remaining vertical interval is a saturated symmetric chain and covers the rest. Thus every one of 2^k bit words gives a valid SCD of this block.

Distinctness: the chain through the unique lowest-rank node of current remaining block has different next edge under the two choices (one vertical at fixed p, one horizontal into different p; distinct actual vertices because source parallel chains disjoint). This first chain can be uniquely identified from output. Remove it and repeat, so the entire bit word is recoverable, hence no double counting. The choices can be made independently in all selected blocks, while keeping the published symmetric chains on every unselected block fixed. A full decomposition uniquely restricts to each chosen block because no constructed chain crosses blocks; product count valid.

## 3. Counting selected blocks
Choose k>=1 and write i=k+u, u>=0. The strengthened condition becomes 2+2u+2j+6k<=n, equivalently u+j<=N−3k. Number of ordered nonnegative (u,j) pairs is binom(N−3k+2,2) if 3k<=N. Thus summing log_2 2^k yields E_n.
For asymptotic, E_n=sum_{k=1}^{floor(N/3)} k[(N−3k)^2/2+O(N)] = N^4/18 ∫_0^1 y(1−y)^2 dy + O(N^3) = N^4/216 + O(N^3) = n^4/3456+O(n^3), standard polynomial Riemann sum (integral=1/12). In particular at n1000 finite exponent E=290,498,838, not a measured number of decompositions but exact certified lower exponent from formula. Additional exact E: n26 145, n32 330, n53 2250, n64 5115, n127 75075, n256 1261491.

## 4. Independent executable finite verification
const assert=(x,m)=>{if(!x)throw Error(m)};
const rank=x=>x.reduce((a,b)=>a+b,0);
const edge=(x,y)=>rank(y)===rank(x)+1&&x.every((v,j)=>v<=y[j]);
const key=x=>x.join(',');
function C(n,i,j,k,p){let X=[p,k,j+k,1+i+j+2*k,1+i+2*j+2*k],V=[X.slice()];let steps=[[2,1+i+j+k+p],[1,1+i+j+k],[0,1+i+k],[4,n-k+p],[3,n-k],[2,n-j-k],[1,n-1-i-j-2*k],[0,n-1-i-2*j-2*k]];for(let [c,end]of steps){assert(X[c]<=end,"negative run");while(X[c]<end){X[c]++;V.push(X.slice())}}return V}
function block(n,i,j,k){return Array.from({length:k+1},(_,p)=>C(n,i,j,k,p))}
function peel(V,bits,n){let a=0,b=V[0].length-1,l=0,h=V.length-1,chains=[];for(let x of bits){let chain=[];if(x===0){for(let t=a;t<=b;t++)chain.push(V[l][t]);for(let p=l+1;p<=h;p++)chain.push(V[p][b]);l++;b--}else{for(let p=l;p<=h;p++)chain.push(V[p][a]);for(let t=a+1;t<=b;t++)chain.push(V[h][t]);h--;a++}chains.push(chain)}assert(l===h,"bad column");chains.push(V[l].slice(a,b+1));let used=new Set;for(let chain of chains){assert(rank(chain[0])+rank(chain.at(-1))===5*n,"symmetry");for(let t=0;t<chain.length;t++){let x=chain[t],q=key(x);assert(!used.has(q),"collision");used.add(q);if(t)assert(edge(chain[t-1],x),"edge");}}assert(used.size===V.flat().length,"coverage");for(let x of V.flat())assert(used.has(key(x)),"missing");return chains.map(c=>c.map(key).join(";")).sort().join("|")}
let vertices=0,ordinaryblocks=0,chosen=0,peels=0,extent=0,negative=0;
for(let n=2;n<=26;n++){let used=new Set;for(let k=0;2+3*k<=n;k++)for(let i=0;2+3*k+2*i<=n;i++)for(let j=0;2+3*k+2*i+2*j<=n;j++){let V=block(n,i,j,k);ordinaryblocks++;let S=2+2*i+4*j+6*k,L=5*n-4-4*i-8*j-13*k;for(let p=0;p<=k;p++){assert(V[p].length===L+1&&rank(V[p][0])===S+p&&rank(V[p].at(-1))===5*n-S-k+p,"ranks");for(let t=0;t<V[p].length;t++){let x=V[p][t],q=key(x);assert(x[0]>=0&&x.at(-1)<=n&&x.every((v,i)=>i===0||x[i-1]<=v),"valid");if(t)assert(edge(V[p][t-1],x),"cover");assert(!used.has(q),"cross C1 collision");used.add(q);vertices++;}}
if(k>=1&&i>=k&&2+2*i+2*j+4*k<=n){chosen++;for(let p=0;p<k;p++)for(let t=0;t<=k;t++){assert(edge(V[p][t],V[p+1][t]),"start");assert(edge(V[p][L-t],V[p+1][L-t]),"end");extent+=2}let all=new Set;for(let z=0;z<2**k;z++){let bits=Array.from({length:k},(_,h)=>z>>h&1);let c=peel(V,bits,n);assert(!all.has(c),"same decomposition");all.add(c);peels++;}assert(all.size===2**k,"wrong count");}}
}
for(let n of [32,53,64,127,256,1000]){let N=Math.floor((n-2)/2),sum=0n;for(let k=1;k<=Math.floor(N/3);k++){let m=N-3*k;sum+=BigInt(k*(m+2)*(m+1)/2)}assert(sum>0n,"zero bound")}
let V=block(20,1,1,4),bad=[];for(let t=0;t<V[0].length;t++)if(!edge(V[0][t],V[1][t]))bad.push(t);assert(bad.length>0,"false grid");negative+=bad.length;
console.log(JSON.stringify({vertices,ordinaryblocks,chosen,extent,peels,negative,bad,status:"PASS"}))

Actual output (0.7 seconds):
{"vertices":273776,"ordinaryblocks":2265,"chosen":556,"extent":3980,"peels":1586,"negative":8,"bad":[3,4,5,16,17,18,19,20],"status":"PASS"}

This verification reconstructs actual C1 Table spans directly (not copying Wen code). It checks 273,776 cumulative actual vertices across every C1 block for n=2..26, no cross-C1 duplicates and all valid sorted tuples and exact cover relations; 2,265 C1 blocks. Of them 556 selected strengthened blocks, exact 3,980 end-strip cover pairs. All 1,586 bit words across those blocks are independently reconstructed and verified saturated, symmetric, complete, and distinct. Note selected widths small at n<=26, so this is control, not scalability claim. 8 negative controls distinguish false full-grid model. Cross-C2..C9 global partition is cited, not independently replayed; this distinction is explicit. The asymptotic lower follows analytically, not finite census.

## 5. Interpretation
This closes Dorward's fixed m=5 branch of Conj1.2 and gives a quantitative lower bound for his Q7.1 in that case. It transfers published existence via robust local binary choices into a count, without assuming every path in a schematic rectangle is valid. A generic reusable lemma is that any disjoint parallel path block with affine rank offsets and enough endpoint strip cover edges admits 2^{width} distinct symmetric-chain partitions by recoverable border peeling. It could apply to other constructed SCDs, but no such extension is claimed. 

Updated prior review: Dorward arXiv:2606.15891v2 (23 Dec 2026) retains Conjecture 1.2; §7 questions numbered in the text above refer to version 1, not current v2. V2 acknowledges Nicolas England’s 2024 thesis (https://archipel.uqam.ca/20011/) and later computation. The m=5 construction itself uses Wen's prior theorem. The present lower bound is not claimed to be first.

## Prior-work and claim scope
Dorward v2 (23 Dec) Conj1.2 retained; proves fixed m=2, credits England 2024 thesis and later computed counts. England sections3.5–3.6 include Wen's construction and lower-dimensional enumeration. Wen 2024 published L(5,n) partition and local endpoint peeling, credited; counting independent strips yields quantitative m5 lower; prior full firstness unconfirmed.

Uses Wen's prior partition theorem, m5 only, not an exact count, no general conjecture or historical priority claim.
