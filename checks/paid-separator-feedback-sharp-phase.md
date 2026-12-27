# Sharp observation cost with paid separators and trusted feedback under one insertion or deletion

Original proof note, 2026-12-27. All results below are in the mathematical model defined here. No physical sensor performance or historical-priority claim.

## Model
All 2^n binary states; arbitrary OR masks including paid empty and universal OR; one global insertion or deletion among anonymous per-packet binary answers; at most r trusted intermediate packet boundaries, deterministic worst-case query count, no within-packet adaptation. Fixed r>=1, asymptotic only. Each packet's length is trusted; the single global insertion or deletion, if it occurs, changes the length of that one packet. The packet schedule is determined by earlier packet feedback, not by answers inside the packet. Let T_r(n) be the optimal worst-case query count for n unknown Boolean bits and at most r intermediate feedback reports. Put h=T_r(n)-n.

## Relevant prior work
Gandikota, Polyanskii and Yang, [Combinatorial Group Testing in Presence of Deletions](https://arxiv.org/abs/2310.09613), 2023, v2 2025, investigate nonadaptive sparse group testing with deletion noise. This note treats the full binary cube, paid empty/universal OR queries, one global insertion or deletion, and trusted intermediate packet feedback. Cheraghchi, [Noise-resilient group testing: Limitations and constructions](https://www.sciencedirect.com/science/article/pii/S0166218X12003009), studies sparse Boolean vectors under false-observation noise and two-round constructions; this is not the same anonymous single-indel model. The earlier nonempty-OR feedback law is documented separately in [Observation indel feedback tradeoff](https://github.com/song0328/research-evidence/blob/df73b94e01d9ab00f9821064088de863323ba112/checks/observation-indel-feedback-tradeoff.md); allowing paid constant queries changes the optimization. Targeted search of adaptive group testing, anonymous deletion/insertion and bounded rounds did not find these exact formulas, but historical priority and peer review are not established.

## Theorem 1: fixed number of feedback boundaries
T_r(n)=n+(sqrt(2(3r+1)/(3r−2))+o(1))*sqrt(n) for every fixed r>=1. r=1 2sqrt2, r=2 sqrt(7/2), r=3 sqrt(20/7). No field or historical priority claim.

### Lower bound
Let h=T−n=O(sqrt(n)), clean all-ones path. Earlier j<r: c_j extra reads over new private singleton variables, z_j empty markers, a_j=c_j−z_j, E_j cumulative, B_j=h−E_j. A common one-deletion shadow of one singleton-run forces ceil(s_j/(z_j+1)) current obligations plus unread future obligations; each OR distinguishes at most one on all-one baseline even with later adaptive packets. Thus d_j≤(z_j+1)B_j+a_j. Terminal new private count u≤B_r, each must be read twice in clean terminal. At r-th packet pin all earlier private bits1; for each earlier nonsingleton OR lacking old support choose one current-variable witness if available, otherwise future witness. At most P=sum prior a_j pins. Preserve earlier all-one transcript. Initially zero roots: paid empties, all unpinned repeated-current private variables0; for radius R, safe once-singleton positions distance>R from roots. Monotone iterate each current nonempty nonsingleton lacking pinned/tested-safe support: if no live (unpinned) future variables, root0; if exactly one live future, remove/set0 and add root. Each W removed charges distinct current OR root. Root and removed sets increase with radius; remaining current ORs have pin, selected farthest safe once witness1, or ≥2 live future (one flip keeps answer). Special fixed1 positions old rereads + prior pins and repetition surplus + nonroot ORs ≤P+a_r−W. Chosen witness1 adjacent to fixed0 occurs only if its farthest safe distance R+1; monotonicity means at most one R per OR. Averaging R≤floor(n^1/4) gives o(sqrt n) such witnesses. At most O(hR)=o(n) once positions fixed/adjacent zero; free current d_r−o(n). Mixed consecutive fixed blocks at most P+a_r−W+o(sqrt n). Split at adjacent opposite fixed symbols; largest component of stable free slots g≥(d_r−o(n))/(P+a_r−W+1+o(sqrt n)). Impose shared deletion shadow on fixed coordinates before/after interval and both adjacent indices within; no conflicting adjacent opposite fixed inside, stable free not adjacent fixed0, fill other shadow bits1. For each selected stable position insert0/1 to get actual states with identical prior all-one and current deletion; each pair differs on only own variable and all other selected stable variables1. Every still-live future variable (u−P−W or more) can be flipped on compatible all-stable1 baseline preserving both prior/current OR answers. Each final OR covers at most one such pair (all other obligations1). Final remaining budget u+B_r thus g≤B_r+P+W. Together all-one run bound d_r≤(z_r+1)B_r+a_r and closure d_r≤(P+a_r−W+o(h))(B_r+P+W)+o(n). Normalize by h: p=P/h, a=a_r/h, y=c_r/h, t=B_r/h, s=y+t; w=W/h≤a. Then D_r=d_r/h²≤min((y−a)t,max_{0≤w≤a}(p+a−w)(p+t+w))+o(1). Earlier nonmarker loss Σ a_j B_j/h²≥p s. When t≥a, product maximized at w=0. For p≤s, average with (y−a)t yields D_r−p s≤yt/2+p[(a+p)/2−y−t/2]≤yt/2≤s²/8; when p>s simply D_r−p s≤yt−p s≤−3s²/4. When t<a, D_r≤(y−t)t≤s²/8. Therefore capacity ≤ max over c_1..c_{r−1} of Σ x_j (1−Σ_{i≤j}x_i)+s²/8+o(1). Dynamic max recurrence A1=1/8, A_{k+1}=1/[4(1−A_k)], since maximize x(1−x)+A_k(1−x)². A_r=(3r−2)/(2(3r+1)). Earlier terminal/unused feedback can pad zero packets, no change. This proves lower. The lower bound follows analytically. Finite decoder checks below independently test the upper construction.

### Matching construction
For r≥2 put t=ceil sqrt(2n/((3r−2)(3r+1))), M=ceil sqrt(t), for j<r use up to 3t data blocks of size B_j=(3r+1−3j)t, zeros before/after every block, every M blocks and both ends use [0,ORall,0] anchors instead of ordinary separator. Added marker overhead ≤3t+O_r(sqrt t). If x=0, ≥2 ORall markers distinguish from nonzero even under single indel (deletion nonzero ≥1 ones vs0; insertion nonzero≥2 vs≤1). For nonzero marker bits known. Candidate edit indices p computed by actual marker feasibility: deletion reconstruct data i<p as y_i, i>p as y_{i−1}, i=p free; insertion i<p as y_i else y_{i+1}. For adjacent 01 anchor, two feasible edits cannot straddle both markers; same observed bit would have to equal0 and1. Hence candidate interval intersects ≤M data blocks (possibly endpoints). For each candidate block query first/last transition singleton where L_i≠R_i in next clean packet. Filter candidate p by those answers. Let a,b extremes. A queried transition strictly inside (a,b) impossible as extreme reconstructions differ. Any unqueried transition inside interval therefore in unique block containing both extremes (otherwise first/last transition strictly inside). For deletion stable-one position inside interval outside that block also impossible: one bounding zero marker lies within interval, forcing a transition between it and this stable-one location by actual extreme feasibility, which would be queried strictly inside. Thus final clean packet reads the unique block containing both extremes (if any), data at endpoints a,b, and all unread future variables. Other outside-block uncertain positions have L=R=0, only deletion at p may yield a single positive needle; binary OR labels distinguish none or one using ceil(log2(n+1)). Insertion has no needle. Known outside interval decoded by shift; no within-packet adaptation. Earlier edit at j uses one extra feedback comparator and a final packet, allowed j≤r−1. Worst overhead after edit at j ≤3jt+B_j+O_r(sqrt t+log n)=(3r+1)t+o(t). If no earlier edit, last acquisition r uses ≤t blocks of size2t with [0,ORall] separators, known nonzero from clean previous packet (r=1 use two or more markers and explicitly distinguish all-zero), marker shift confines ambiguity to a single block, reread <=2t. No edit exact data. Total overhead (3r+1)t+o(t); capacities sum early 3t*Σ_{j<r}B_j +2t² =[(3r−2)(3r+1)/2]t² ≥n, trim only decreases. Matches lower. For r=1, take z≥2 paired [0,OR_all] separators and z+1 data blocks, each of size at most ceil(n/(z+1)). If the true input is zero, a deletion creates no 1 and an insertion at most one 1. If nonzero, at least two universal markers are 1, so it is distinguishable. On a nonzero input, feasible edit indices cannot straddle a 01 separator: the same observed coordinate would have to equal both 0 and 1. Therefore uncertainty is confined to one block, whose bits can be reread in the final packet. The overhead is at most 2z+ceil(n/(z+1)); choosing z near sqrt(n/2) gives 2sqrt(2n)+O(1). Fixed r only.

## Theorem 2: growing feedback
h=T(n,r)−n, n≤(r+1)h+h(h−1)/2 for all integers n,r≥1. If r→∞ and r/√n→λ finite, h/√n→sqrt(λ²+2)−λ. If √n<<r<<n, h~n/r. For r≥n−1 h=1; dense exact when ceil(n/(r+1))≤3 by exact star capacity recurrence. No finite exact general n,r claim.

### Exact finite lower bound
On x*=all ones clean path must read each private singleton: x_i differs only in that read. Early packet j has d_j new distinct singleton, c_j extra reads; cumulative E_j and B_j=h−E_j≥0. Let s_j new positions once, t_j new variables repeated, z_j empty query. t_j≤c_j−z_j. Some contiguous one-run has ≥ceil(s_j/(z_j+1)) new once positions. Deleting a 1 on x* or deleting the flipped singleton for each x_i in the run yields same packet history; all unseen x_i also share. On edited x* branch each such singleton plus all future unseen singleton must be read even with adaptation. Thus s_j≤(z_j+1)B_j, d_j≤(c_j+1)B_j for B_j≥1; if B_j=0 then d_j≤c_j. In last packet each new singleton must occur twice, so d_last≤B_r. Sum n≤Σc_jB_j+ΣB_j+B_r+Σ_{B_j=0}c_j. If B_j=0 for any j then B_r=0, and nonquadratic terms ≤rh+h; else ≤(r+1)h. Exact telescoping Σc_jB_j=(h²−B_r²−Σc_j²)/2≤h(h−1)/2 because c_j and B_r nonnegative integers and Σc_j=h−B_r. Empty prior stages pad early stop. Solve h ≥ sqrt((r+1/2)²+2n)−(r+1/2).

### Uniform construction and asymptotic analysis
For r/√n→λ finite and r→∞, choose H=ceil(sqrt(r²+2n)−r+ε√n), m=floor(min(√r,H^(1/3))), m→∞, m=o(r), m=o(H), L=3m+1, t=floor(H/L). First r−m packets use ≤H singleton data each, no markers. First observed length error implies fault spent, one final clean packet rereads all current+future once, overhead≤H. Clean first packets decoded. Tail m boundaries use fixed-r sparse-anchor construction of previous root theorem with actual global OR_all, valid whether earlier-known bits positive or zero. Tail capacity ((3m−2)(3m+1)/2)t²; no terminal capacity counted. Let Hhat=Lt≥H−(L−1). Capacity loss against rH+H²/2 ≤4mH+3H²/(2L)=o(H²). Since rH+H²/2≥n+εsqrt(2)n, enough data slots eventually. Tail marker/recovery overhead E≤(m−1)(2ceil(3t/M)+3)+2M+2+ceil log2(n+1), M=ceil√t. E=O(sqrt(mH)+m+log n)=o(H). Thus limsup with ε→0 matches lower. For r≫√n and r=o(n), no-marker r+1 equally-sized groups cost n+ceil(n/(r+1)); lower implies h~n/r. For r≥n−1 one bit per packet, h=1 since an edit-in-one-private-read needs at least one extra answer. Exact star recurrence C_r(H)=max_{B≤H}[(H−B+1)B+C_{r−1}(B)] for H>0, C_0(H)=H; for H≤3, induct C_r=H(r+1), as (r+1)H−(H−B+r+1)B=(H−B)(r+1−B)≥0 for B<H≤3, r≥1. So full no-marker exact for h1..3 thresholds.

## Independent finite checks
These checks test the decoder and integer budget formulas, not extrapolation to the asymptotic result. Four independently enumerated marker-compatible history families and four paired marker families:

```json
{
  "anchor": [
    {
      "B": [
        2,
        2,
        2,
        2
      ],
      "M": 2,
      "queries": 19,
      "hist": 5632,
      "branches": 8192,
      "worlds": 15104,
      "maxBlock": 2,
      "maxComp": 4,
      "maxNeedle": 1
    },
    {
      "B": [
        1,
        3,
        1,
        2
      ],
      "M": 2,
      "queries": 18,
      "hist": 2816,
      "branches": 3840,
      "worlds": 7168,
      "maxBlock": 2,
      "maxComp": 3,
      "maxNeedle": 1
    },
    {
      "B": [
        2,
        2,
        1,
        3,
        1
      ],
      "M": 3,
      "queries": 21,
      "hist": 12032,
      "branches": 17408,
      "worlds": 33280,
      "maxBlock": 3,
      "maxComp": 5,
      "maxNeedle": 1
    },
    {
      "B": [
        3,
        1,
        1
      ],
      "M": 1,
      "queries": 17,
      "hist": 784,
      "branches": 960,
      "worlds": 1696,
      "maxBlock": 1,
      "maxComp": 2,
      "maxNeedle": 1
    }
  ],
  "paired": [
    {
      "B": [
        1,
        2
      ],
      "history": 48,
      "max": 2
    },
    {
      "B": [
        2,
        2,
        2
      ],
      "history": 608,
      "max": 2
    },
    {
      "B": [
        1,
        3,
        2
      ],
      "history": 608,
      "max": 3
    },
    {
      "B": [
        4,
        4
      ],
      "history": 1536,
      "max": 4
    }
  ],
  "method": "Enumerate every marker-compatible candidate edit and tested assignment for observed histories in four unrelated block-size arrays; choose first/last transitions, verify all remaining uncertain outside-block at most one positive; signatures injective after final known queries and labels. Supplemental ordinary paired block exhaustive candidate reconstructions."
}
```

Full actual-input replay with 12 bits: 139,258 distinct-input edited first-packet histories and 49,141 edited second-packet histories decoded exactly. One universal marker alone fails the zero-world shortcut, so beginning and ending universal markers are part of the construction. A separate 10-bit hybrid policy and 6-bit dense-feedback policy were tested by posterior-class signature injectivity. The examples below are exact integer budget calculations, not brute force over the stated n:

```json
[
  {
    "n": "1000000000000",
    "r": "1000000",
    "H": "752051",
    "m": "90",
    "t": "2775",
    "M": "53",
    "cap": "1031623811660",
    "E": "28539",
    "upper": "780590",
    "lower": "732051",
    "ok": true
  },
  {
    "n": "100000000000000000000",
    "r": "10000000000",
    "H": "7340508076",
    "m": "1943",
    "t": "1259092",
    "M": "1123",
    "cap": "100332719748742295452",
    "E": "13073917",
    "upper": "7353581993",
    "lower": "7320508076",
    "ok": true
  },
  {
    "n": "1000000000000",
    "r": "1000",
    "H": "1464214",
    "m": "31",
    "t": "15576",
    "M": "125",
    "cap": "1039069389318",
    "E": "22822",
    "upper": "1487036",
    "lower": "1413214",
    "ok": true
  },
  {
    "n": "1000000000000",
    "r": "1000000000",
    "upper": "1000",
    "lower": "1000"
  }
]
```

## Reproduce integer phase bounds (JavaScript)

```js
function isqrt(n){let a=0n,b=1n;while(b*b<=n)b*=2n;while(b-a>1n){let m=(a+b)/2n;if(m*m<=n)a=m;else b=m;}return a}
function ceilDiv(a,b){return (a+b-1n)/b}
function low(n,r){let l=0n,h=n;function cap(x){return (r+1n)*x+x*(x-1n)/2n}while(l+1n<h){let m=(l+h)/2n;if(cap(m)>=n)h=m;else l=m}return h}
function cube(n){let l=0n,r=1n;while(r*r*r<=n)r*=2n;while(r-l>1n){let m=(r+l)/2n;if(m*m*m<=n)l=m;else r=m;}return l}
for(const [n,r,H] of [[10n**12n,10n**6n,752051n],[10n**20n,10n**10n,7340508076n],[10n**12n,1000n,1464214n]]){let m=[isqrt(r),cube(H)].sort((a,b)=>a<b?-1:1)[0],L=3n*m+1n,t=H/L,M=isqrt(t);if(M*M<t)M++;let cap=(r-m)*H+(3n*m-2n)*L*t*t/2n;let log=BigInt(n.toString(2).length);const E=(m-1n)*(2n*ceilDiv(3n*t,M)+3n)+2n*M+2n+log;if(cap<n)throw Error('capacity');console.log(String(n),String(r),String(low(n,r)),String(H+E))}
const n=10n**12n,r=10n**9n;if(low(n,r)!==1000n||ceilDiv(n,r+1n)!==1000n)throw Error('dense exact');console.log('all arithmetic checks passed');
```

## Reproduce the local sparse-anchor decoder structure (JavaScript)

The following exhaustive finite checker uses nonzero-input marker bits (known 0/1). It enumerates all distinct one-edit histories and every marker-compatible tested assignment. After the actual comparison answers split a history, it verifies that each remaining outside-block uncertain mask has at most one positive bit and that the final query signature distinguishes the possibilities. Unknown global bits are read as singletons; the marker shortcut for zero uses the two universal end anchors separately as in the proof.

```js
function verifyAnchor(B,M){let Q=[],blocks=[],markers=new Map(),next=0;
function anchor(){for(let a of [0,1,0]){markers.set(Q.length,a);Q.push(-1)}}
anchor();for(let g=0;g<B.length;g++){let L=Q.length;for(let k=0;k<B[g];k++)Q.push(next++);blocks.push([L,Q.length-1]);if(g===B.length-1||(g+1)%M===0)anchor();else{markers.set(Q.length,0);Q.push(-1)}}
let hist=new Map;function output(x){return Q.map((b,i)=>b<0?markers.get(i):((x>>b)&1)).join("")}
for(let x=0;x<1<<next;x++){let w=output(x);for(let p=0;p<w.length;p++)hist.set(w.slice(0,p)+w.slice(p+1),1);for(let p=0;p<=w.length;p++)for(const a of "01")hist.set(w.slice(0,p)+a+w.slice(p),0)}
let maxBlock=0,maxComp=0,maxNeedle=0,branches=0,worlds=0;
for(let [y,del] of hist){let V=[];for(let p=0;p<(del?Q.length:y.length);p++){for(const a of del?"01":"0"){let v=del?y.slice(0,p)+a+y.slice(p):y.slice(0,p)+y.slice(p+1);if([...markers].some(([i,a])=>+v[i]!==a))continue;let x=0;for(let i=0;i<Q.length;i++)if(Q[i]>=0&&v[i]==="1")x|=1<<Q[i];V.push({p,x});}}if(!V.length)throw Error("none");
let lo=Math.min(...V.map(v=>v.p)),hi=Math.max(...V.map(v=>v.p));let Bs=blocks.filter(([l,u])=>u>=lo-1&&l<=hi+1);maxBlock=Math.max(maxBlock,Bs.length);let comp=new Set;
for(const [l,u] of Bs){let I=[];for(let i=l;i<=u;i++){let L=y[i],R=y[i+(del?-1:1)];if(L!==R)I.push(i)}if(I.length){comp.add(I[0]);comp.add(I.at(-1))}}
maxComp=Math.max(maxComp,comp.size);let groups=new Map;for(const v of V){let key=[...comp].map(i=>v.x>>Q[i]&1).join("");if(!groups.has(key))groups.set(key,[]);groups.get(key).push(v)}
for(let arr of groups.values()){branches++;worlds+=arr.length;let l=Math.min(...arr.map(v=>v.p)),u=Math.max(...arr.map(v=>v.p));let C=blocks.find(([a,b])=>a<=l&&u<=b)??[];let fixed=new Set([...comp,l,u].filter(i=>i>=0&&i<Q.length&&Q[i]>=0).map(i=>Q[i]));if(C.length)for(let i=C[0];i<=C[1];i++)fixed.add(Q[i]);let unknown=[];for(let i=0;i<next;i++)if(!fixed.has(i)&&arr.some(x=>((x.x^arr[0].x)>>i)&1))unknown.push(i);for(let v of arr){let n=unknown.filter(i=>v.x>>i&1).length;if(n>1)throw Error("more than one needle");maxNeedle=Math.max(maxNeedle,n)}
let signatures=new Map;for(let v of arr){let key=[...fixed].map(i=>v.x>>i&1).join("")+":"+unknown.find(i=>v.x>>i&1);if(signatures.has(key)&&signatures.get(key)!==v.x)throw Error("alias");signatures.set(key,v.x)} }}
return {B,M,queries:Q.length,hist:hist.size,branches,worlds,maxBlock,maxComp,maxNeedle}}
console.log([verifyAnchor([2,2,2,2],2),verifyAnchor([1,3,1,2],2),verifyAnchor([2,2,1,3,1],3),verifyAnchor([3,1,1],1)]);
```
