# P07 puzzle16 — full proof of Lyudogovskiy Conjecture 6.1
Independent mathematical audit completed. Primary Fedor B. Lyudogovskiy, Degree Maximizers near a Staircase in the Partition Graph, arXiv:2612.35794v1 https://arxiv.org/html/2612.35794v1, dated 9 Dec (listed 23 Dec), Section 6 Conjecture 6.1. Source says both graph stabilizations and both quadratic differences open. isitsolved registry currently lists exact question posed-7008 https://isitsolved.com/posed lines300–302; read-only, no POST or contact. Prior queries exact title, ID, author, offset, Conj6.1, AI registry names (TrureTuring, Hexagon, aiXiv, Zenodo, EvidencePress, isitsolved, Luminary, AIRR). Retrieved no resolution; do not assert world-first. Primary prior Briand DApplMath314(2022)162–168 https://doi.org/10.1016/j.dam.2022.02.012 and author's prior arXiv:2603.24141,2603.27248 are credited through current paper's Lemma2.1 and Cor3.2.

## Statement
For fixed h≥0, H(k²+h) mutually isomorphic k≥h+2, H(k(k+1)+h) mutually isomorphic k≥h+1. Exact differences e_square(h+1,h)-e_square(h+2,h)=2h²+h+1 (h≥0); e_product(h,h)-e_product(h+1,h)=4h²−2h+2 (h≥1). All four parts proved, and a full description of extra edges at first admissible boundary.

## Setup from source
T_a=a(a+1)/2, δ_a descending staircase (a,...,1). D symmetric difference of cells. Vertices H(q) are (U,V) with total q and d(U)+d(V)=rho(q). Edges D(U,U')+D(V,V')=2. For profile(a,b) write u=q-T_a-T_b, 0≤u≤min(a,b) by Lemma3.1; U=λ_a(P,Q), V=λ_b(R,S), where total weights |P|+|Q|+|R|+|S|=u. Source Lemma2.1 explicitly maps partitions with a distinct sizes and residual ≤a to these pairs, and inverse λ_a(P,Q)=(δ_a multiset-union Q)+P' (conjugate). The diagram is disjoint union δ_a plus upper R_a(P) and lower R_a(Q)^transpose, with R_a(P)={(i,a+1−i+l):1≤i≤a,1≤l≤P'_i}; see Lemma4.2. Write M_P largest part, empty 0.
For fixed h, square q=k²+h, k≥h+1, profiles (a,b)=(k+j,k−1−j), u=h−j(j+1)≥0. Product q=k(k+1)+h, k≥h, k≥1, profiles (a,b)=(k+j,k−j), u=h−j²≥0. At h=0, product k≥1. Cor3.2 all allowable j independent of k within interval; if u≥0 then a,b≥0 in these ranges. The label set (j,P,Q,R,S) depends only on h and interval family.

## Lemma A — anti-diagonal boundary guard gives exact same-profile edges
Consider U and U' in same profile a, with respective actual residuals i,i'≤u≤a. On exterior anti-diagonal row+column=a+2, cells indexed by row 1..a+1, their upper additions occupy prefix 1..M_P and lower additions occupy suffix a+2−M_Q..a+1. These are disjoint as M_P+M_Q≤i≤a. Remaining gap interval is [M_P+1,a+1−M_Q], length a+1−M_P−M_Q≥a+1−u; similarly gap G' for U'. If upper R_a(P) and lower R_a(Q')^transpose overlap at ANY cell, then a+2≤row+column≤M_P+M_Q'. This forces M_P+1 > a+1−M_Q', so G entirely right of G'. Same if upper R_a(P') intersects lower R_a(Q)^transpose, gaps disjoint with order reversed. Their symmetric difference along the exterior diagonal is then |G|+|G'|≥2(a+1−u).
If a≥u+1, overlap implies D(U,U')≥4, impossible for an edge of H. Thus for any actual same-profile edge with no cross overlap in either component, D_total exactly equals sum of four partition differences (as in source lemma4.2 but locally rather than globally).
If a=u and there is cross overlap in an edge, the diagonal lower bound is 2. Both gaps must have length1; hence M_P+M_Q=a and M_P'+M_Q'=a. Since sums of their actual weights ≤a, they have exactly one part each (if nonempty) and actual residuals i=i'=a. All remaining labels R,S empty in both; V=V'=δ_b. The a+1 choices (P,Q)=((z),(a−z)) for integer z=0..a, interpreting 0 as empty, add exactly a cells on the diagonal, omitting one position. All distinct pairs differ by exactly 2 cells, forming a clique. In four-part label tree the distance between z and z' is 2|z−z'| so the baseline graph is the length-a path. Therefore exact additional edges a(a−1)/2 (also 0 for a=0,1). Symmetric for b=u; for u>0 the two families cannot coincide because full residual sits on different components, so additions disjoint. When u=0 each family has no extra edge, no double count.
Conversely every pair in one profile with total label D=2 is an actual edge: taking union of disjoint additions within each diagram, the symmetric difference cannot increase under union and label maps preserve separate distances. Different labels produce distinct diagrams by source Lemma2.1. Equal total weight forces nonzero even distance, hence ≤2 implies exactly2. This rules out loss of any baseline edge. All extra edges of same profile classified.

## Lemma B — exact cross-profile edges
Each adjacent pair has D(U,U')+D(V,V')=2; either one component unchanged or each differs by a cell. Distinct-size count changes by at most one for adding/removing a cell, so changed profile necessarily (a,b)→(a+1,b−1) after swapping endpoints if needed. An unchanged component cannot change its d; profile sum fixed, thus both components differ by one cell. U cannot lose a cell while gaining one distinct size because |U|−1≤T_a+u−1≤T_a+a−1<T_{a+1}; hence U' is U plus one cell, V' is V minus one. To attain a+1 distinct, |U|≥T_{a+1}−1=T_a+a; forces u=a, all residual in U, U'=δ_{a+1}, U is any one-corner deletion of δ_{a+1}, V=δ_b. Conversely all these a+1 choices for U and b choices for V' valid: removing any corner of a staircase with r distinct sizes leaves r−1 distinct (for r≥1). Distinct choices yield disjoint graph edges. Thus (a+1)b cross-profile edges, counted once in direction of increasing a. Target residual u'=u+b−a−1=b−1, consistent with source.

## Conjecture exact arithmetic
Baseline graph for each j is graph of quadruple partitions total u with adjacency total D=2. It depends only on u; disjoint union over j independent of k. By Lemmas A/B only extras occur if u=a or u=b. In square, u=a iff h-j(j+1)=k+j ⇔ h=k−1+(j+1)², and admissibility h≤k−1 forces k=h+1, j=−1. u=b iff h=k−1+j², so k=h+1, j=0. Thus stable k≥h+2 has exactly baseline. At boundary h+1, two profile fibres (a,b)=(h,h+1),(h+1,h) each have smaller coordinate u=h, giving total same-profile extras h(h−1). Only possible cross-profile direction j−1→j0 gives (h+1)² edges, total 2h²+h+1. At h=0 each profile residual=0, same extras0, cross1, stable two isolated vertices.
In product, u=a iff h=k+j(j+1), u=b iff h=k+j(j−1). Since h≤k and integer products nonnegative, equalities only k=h, j∈{−1,0} or j∈{0,1} respectively; product h=0 stable every k≥1. At h≥1 first boundary k=h, j=0 gives both a=b=u=h, extras h(h−1). j=−1 gives a=u=h−1, j=+1 gives b=u=h−1, combined extras (h−1)(h−2). Cross-profile directions −1→0 and 0→1 each h(h+1), total 2h(h+1). Adding gives 4h²−2h+2. For k≥h+1 no extra, same labels produce isomorphism. All requested identities proved.

## Exact independent direct control
Independent JS enumerates actual partitions by increasing distinct sizes, then positive multiplicities to total weight; NOT using quadruple map to generate candidates. Enumerate all pairs for each a,b, then delete actual corner cells from either component, index common predecessor; each edge has unique predecessor (intersection), so count exactly. h=0..10, 65 instances (h0 5 + 10*6), 276,635 vertices and 3,209,394 adjacency edges counted; first boundary and next two k in each family, product h0 k1,2. All exact differences and stable edge counts, stable ZERO cross-profile edges, all PASS. Outputs [node count,total edge count,cross-profile count] for boundary/next/next:
h0 s[2,1,1],[2,0,0],[2,0,0]; p[1,0,0],[1,0,0].
h1 s8:16/4,12/0,12/0; p6:10/4,6/0,6/0.
h2 s30:91/9,80/0,80/0; p22:66/12,52/0,52/0.
h3 s88:374/16,352/0,352/0; p68:282/24,250/0,250/0.
h4 s238:1285/25,1248/0,1248/0; p187:982/40,924/0,924/0.
h5 s584:3884/36,3828/0,3828/0; p470:3016/60,2924/0,2924/0.
h6 s1360:10687/49,10608/0,10608/0; p1106:8422/84,8288/0,8288/0.
h7 s2992:27294/64,27188/0,27188/0; p2468:21808/112,21624/0,21624/0.
h8 s6336:65657/81,65520/0,65520/0; p5270:53098/144,52856/0,52856/0.
h9 s12920:150208/100,150036/0,150036/0; p10846:122800/180,122492/0,122492/0.
h10 s25586:329459/121,329248/0,329248/0; p21624:271882/220,271500/0,271500/0.
Source earlier checking h≤10 boundary counts known; direct test emphasizes validating proof; not claimed new finite computations. Negative h2 boundary: square 9 cross+2 same extra and product12 cross+2 same extra; false simpler assertion "all edges preserve profiles" or "nested label is distance preserving at residual endpoint" fails. Typed transfer: previous boundary interval disjointness and exact slack capacity; adds anti-diagonal projection to force minimum distance, then residual exhaustion isolates complete clique exception and transfer between profiles. Strong direct source method predecessor enumeration exact; no graph causal superiority or speed claim.


```javascript

const T=a=>a*(a+1)/2;
const cache=new Map();
function parts(d,w){
 let key=d+":"+w;if(cache.has(key))return cache.get(key);let out=[];
 function sizes(prefix,next,left,n){
 if(n===0){
 let arr=[],suffix=Array(prefix.length+1).fill(0);for(let i=prefix.length-1;i>=0;i--)suffix[i]=suffix[i+1]+prefix[i];
 function mult(i,rem){if(i===prefix.length){if(rem===0)out.push(arr.slice().reverse());return}let p=prefix[i];for(let c=1;c*p<=rem-suffix[i+1];c++){for(let j=0;j<c;j++)arr.push(p);mult(i+1,rem-c*p);arr.length-=c}}mult(0,w);return;
 }
 for(let p=next;p*n+n*(n-1)/2<=left;p++)sizes([...prefix,p],p+1,left-p,n-1);
 }
 if(d===0){if(w===0)out=[[]]}else if(w>=T(d))sizes([],1,w,d);
 cache.set(key,out);return out;
}
function count(k,h,kind){
 let q=kind==="s"?k*k+h:k*(k+1)+h,sum=kind==="s"?2*k-1:2*k, pairs=[],nodes={};
 for(let a=0;a<=sum;a++){let b=sum-a,u=q-T(a)-T(b);if(u<0)continue;let j=a-k;for(let i=0;i<=u;i++)for(let U of parts(a,T(a)+i))for(let V of parts(b,T(b)+u-i)){pairs.push({U,V,j});nodes[j]=(nodes[j]||0)+1}}
 let pred=new Map();
 function removals(p){let rs=[];for(let i=0;i<p.length;i++)if(i===p.length-1||p[i]>p[i+1]){let r=p.slice();r[i]--;if(r[i]===0)r.pop();rs.push(r)}return rs}
 for(let z=0;z<pairs.length;z++){let {U,V}=pairs[z];for(let w of removals(U)){let key=w.join(",")+"|"+V.join(",");if(!pred.has(key))pred.set(key,[]);pred.get(key).push(z)}for(let w of removals(V)){let key=U.join(",")+"|"+w.join(",");if(!pred.has(key))pred.set(key,[]);pred.get(key).push(z)}}
 let edges=0,within=0,between=0,profile={};for(let zs of pred.values())for(let x=0;x<zs.length;x++)for(let y=x+1;y<zs.length;y++){let j=pairs[zs[x]].j,l=pairs[zs[y]].j;edges++;if(j===l){within++;profile[j]=(profile[j]||0)+1}else{between++}}
 return {kind,k,h,n:pairs.length,edges,within,between,nodes,profile}
}
function check(H){let table=[],totalN=0,totalE=0;
 for(let h=0;h<=H;h++){let sq=[0,1,2].map(d=>count(h+1+d,h,"s"));if(sq[0].edges-sq[1].edges!==2*h*h+h+1||sq[1].edges!==sq[2].edges||sq[1].between||sq[2].between)throw Error(JSON.stringify(sq));for(let x of sq){totalN+=x.n;totalE+=x.edges}
 let pr=h===0?[count(1,0,"p"),count(2,0,"p")]:[0,1,2].map(d=>count(h+d,h,"p"));if(h>0&&(pr[0].edges-pr[1].edges!==4*h*h-2*h+2||pr[1].edges!==pr[2].edges||pr[1].between||pr[2].between))throw Error(JSON.stringify(pr));for(let x of pr){totalN+=x.n;totalE+=x.edges}
 table.push({h,s:sq.map(x=>[x.n,x.edges,x.between]),p:pr.map(x=>[x.n,x.edges,x.between])})}
 return {H,totalN,totalE,table}
}
text(check(10));
```


## Root independent audit 16:13 KST
Primary arXiv:2612.35794v1 Conjecture6.1, Lemma2.1 coordinates, Lemma3.1 residual, Cor3.2 verified. The new guard is a local comparison not global pairwise disjointness: overlap implies row≤largest upper part, col≤largest lower part, row+col≥a+2 outside staircase; hence gap intervals disjoint. Two gaps contribute at least 2(a+1−u) actual symmetric difference, so for u<a impossible on an edge. At u=a only unit gaps, both partitions consist exactly of single nonempty parts (or one empty) and consume all residual. Extra same-profile clique minus path count a(a−1)/2. Label edges never lost by triangle/subadditivity of set symmetric difference and even total weight. Cross-profile possible only a gain by one addition and b loss by one removal, force full residual a and exactly two staircase corner choices, (a+1)b. Independently checked arithmetic for j and both boundary sums, including h=0 and h=1. Second independent unrestricted integer partition recursion then explicit all-pair Ferrers-row distance (not predecessor indexing or author's distinct-size enumeration), h0..3 exact:
```json
[
  {
    "h": 0,
    "s": [
      [
        2,
        1,
        1
      ],
      [
        2,
        0,
        0
      ],
      [
        2,
        0,
        0
      ]
    ],
    "p": [
      [
        1,
        0,
        0
      ],
      [
        1,
        0,
        0
      ]
    ]
  },
  {
    "h": 1,
    "s": [
      [
        8,
        16,
        4
      ],
      [
        8,
        12,
        0
      ],
      [
        8,
        12,
        0
      ]
    ],
    "p": [
      [
        6,
        10,
        4
      ],
      [
        6,
        6,
        0
      ],
      [
        6,
        6,
        0
      ]
    ]
  },
  {
    "h": 2,
    "s": [
      [
        30,
        91,
        9
      ],
      [
        30,
        80,
        0
      ],
      [
        30,
        80,
        0
      ]
    ],
    "p": [
      [
        22,
        66,
        12
      ],
      [
        22,
        52,
        0
      ],
      [
        22,
        52,
        0
      ]
    ]
  },
  {
    "h": 3,
    "s": [
      [
        88,
        374,
        16
      ],
      [
        88,
        352,
        0
      ],
      [
        88,
        352,
        0
      ]
    ],
    "p": [
      [
        68,
        282,
        24
      ],
      [
        68,
        250,
        0
      ],
      [
        68,
        250,
        0
      ]
    ]
  }
]
```
Conjecture all four assertions follows. Finite source table credited; general proof not finite sweep. Historical priority unconfirmed. 4.9 exact scoped resolution.
