# Random regular directed cycle-factors: larger additive excess

## Primary and scope
Rishikesh Gajjala, *The Clique Construction Is Not Extremal for Random Cycle-Factors*, ISAAC 2026, publication 2 Dec 2026, DOI https://doi.org/10.4230/LIPIcs.ISAAC.2026.28 . Actual publisher PDF https://drops.dagstuhl.de/storage/00lipics/lipics-vol399-isaac2026/LIPIcs.ISAAC.2026.28/LIPIcs.ISAAC.2026.28.pdf inspected. Corollary 10 and Section 5 (pp. 28:9–10) give excess Ω(k/d²) over kH_d, with determination of its order open; the paper's X_d construction has excess 6d^-2+O(d^-3) on two blocks. The original FOCS 2025 conjecture, arXiv:2507.19417v2, was already disproved by that work. Earlier preprint arXiv:2604.26101v1, Section 6, has the same quantitative statement. The current conference version confirms it. Literature search found no stronger excess bound than this, but firstness remains unverified. Their Observation 7 (preprint Observation 8) is the known path contraction and cycle count identity used below, credited. No claim to solve exact M_d, upper excess order, asymptotic leading constant conjecture, or undirected loopless case.

## Theorem
For every integer d≥1024 and k≥3, there is a simple directed d-in/out-regular graph on kd vertices, with loops allowed and each vertex looped, whose uniformly random cycle-factor has expected cycle count at least

  k H_d + (k/256) d^(-1-1/(k-1)).

In particular every fixed k≥3 improves the previously published additive lower bound by an unbounded factor d^(1-1/(k-1)), and uniformly for k≥1+ln d the gain is Ω(k/d), a factor d larger than Ω(k/d²). The k=2 prior remains unchanged. The graph is strongly connected: each block internally is a complete digraph minus a disjoint matching of arcs, hence strongly connected (every deleted arc has a two-step path through a third vertex); the directed block cycle links all blocks when s≥1.

## Construction
Set s = floor(d^((k−2)/(k−1))/16). Then 1≤s≤d/16. Take k vertex-disjoint complete looped digraphs D_i, i modulo k, each on d vertices. In each block distinguish mutually disjoint vertices u_{i,1},...,u_{i,s},v_{i,1},...,v_{i,s}. Delete u_{i,j}→v_{i,j} and add u_{i,j}→v_{i+1,j}, for j=1,...,s. The removed arcs have mutually disjoint endpoints. Every changed tail loses and gains one outgoing edge; every changed head loses and gains one incoming edge. All other degrees unchanged. No loops deleted, no parallel arcs. All cycle-factor maps are permutations.

## Lemma: local cycle gain when forbidding disjoint arcs
Let m≥4, 0≤h≤m/4 (integers), and forbid h mutually endpoint-disjoint non-loop directed arcs in the complete looped m-vertex graph. Write N(m,h), T(m,h) for the count and sum of cycles of permutations avoiding them. The identity for an imposed j-subset of these arcs is count (m−j)!, cycle sum (m−j)! H_{m−j}: each imposed arc is a disjoint path of length one, contract to an atom, preserving cycle count, and use the uniform complete-permutation mean H. Thus inclusion-exclusion gives
  N = Σ_{j=0}^h (-1)^j binom(h,j)(m−j)!,
  T = Σ_{j=0}^h (-1)^j binom(h,j)(m−j)! H_{m−j}.
By union bound N≥(1−h/m)m!>0 and N≤m!. Define A_j=binom(h,j)(m−j)!(H_m−H_{m−j}) ≥0 for j≥1. Then T−H_m N= A_1−A_2+A_3−... . For 1≤j<h,
  A_{j+1}/A_j = (h−j)/[(j+1)(m−j)] * [1+1/((m−j)(H_m−H_{m−j}))].
As m−j≥3m/4 and H_m−H_{m−j}≥j/m, the ratio is ≤(1/3)(1/2)(7/3)=7/18<1/2. Consequently the alternating sum is ≥A_1/2 (if h=1, equals A_1; if h=0 both sides zero). Since A_1=h(m−1)!/m and N≤m!, this proves
  T/N ≥ H_m + h/(2m²).
In particular in any block with no crossing, the expected cycle gain is at least g=s/(2d²).

## Crossing control
For every global cycle-factor let a_i be the number of selected crossing arcs from D_i to D_{i+1}. Balance of permutation rows and columns in D_i forces a_i=a_{i−1}, so all a_i=a between 0 and s. Let N_a be count with common a. Zero-crossing count N_0=N(d,s)^k. For fixed a, select a of the s possible crossing arcs at each of the k interfaces, at most binom(s,a)^k possibilities. Each block has d−a outgoing rows and d−a incoming columns unused by these selected crossing arcs, and at most (d−a)! bijections between them. Hence
  N_a/N_0 ≤ [binom(s,a)(d−a)! / ((1−s/d)d!)]^k
    ≤ [(s/d)^a/(a!(1−s/d))]^k ≤ (2s/d)^(ak), a≥1.
The middle step follows termwise (s−j)/(d−j) ≤ s/d in falling factorials. Last uses a!≥1 and (1−s/d)^−1≤2≤2^a.

For each fixed crossing choice with nonempty completions, conditional residual permutations of different blocks are independent and uniform over allowed local bijections. In a block, the a tails whose outgoing rows were externally used and a heads whose incoming columns were externally used are disjoint. Add an artificial arc from each of those tails to a distinct one of those heads by any fixed bijection. This completes each local bijection to a permutation of d vertices, with the artificial arcs fixed. Contract those a disjoint artificial arcs to atoms. The remaining free arcs correspond bijectively to a complete permutation on m=d−a atoms except for surviving forbidden arcs. Each original forbidden arc whose tail has an unused row and head unused column survives; neither endpoint can be one of the paired vertices (the original forbidden tails and heads are globally disjoint in the block). Thus the surviving forbidden arcs are still nonloop and mutually endpoint-disjoint, at most h≤s≤m/4 since s≤d/16. The lemma applies, giving expected cycle count of the contracted permutation at least H_m. A cycle in this contracted permutation which does not meet an artificial atom is an actual internal cycle of the original local map. At most a cycles meet artificial atoms. So expected actual internal cycles per block at least H_{d−a}−a ≥ H_d−2a, because H_d−H_{d−a} ≤a (each reciprocal ≤1). Real global cycles crossing block boundaries only add nonnegative counts. This establishes conditional global mean ≥k(H_d−2a), also after averaging crossing choices at given a. No false assumption that external arcs are independent; only fixed-crossing conditional residual choices factor.

Let x=(2s/d)^k ≤1/512. With R_a=N_a/N_0≤x^a, the unconditional excess divided by k is at least
  [g−Σ_{a≥1} 2a R_a]/[1+Σ_{a≥1}R_a].
The penalty ≤2 Σ_{a≥1}a x^a=2x/(1−x)^2≤3x and the denominator ≤1/(1−x)≤2. Using s≤d^((k−2)/(k−1))/16 gives
  (3x)/(s/(4d²)) = 12*2^k*s^(k−1)/d^(k−2) ≤ 12*2^k/16^(k−1)=192/8^k≤3/8<1
for k≥3. Numerator ≥s/(4d²) and therefore excess ≥k s/(8d²). Finally d≥1024, k≥3 imply d^((k−2)/(k−1))/16 ≥2; floor is at least half this number, so s≥d^((k−2)/(k−1))/32. Substituting proves the stated bound. For k≥1+ln d, d^(−1/(k−1))≥e^-1. This is an all-k≥3 quantitative lower bound, not an estimate of the actual maximum.

## Exact controls
V8 BigInt, no floats in arithmetic. Direct enumeration on actual adjacency maps for d=2..5, s=1..floor(d/2), k=2,3, not just formula replay. Total 1,475,464 cycle-factor permutations across 12 graphs. For every graph checked degrees, zero crossing counts and cycle sum against inclusion-exclusion, total per-a bound and per-a cycle count lower bound. Negative controls show overly large s and low k can hurt, e.g. d4,s2,k3 excess −185/468; d4,s1,k2 exact zero. Positive d3,s1,k3 excess 1/9; d4,s1,k3 1/7; d5,s1,k3 7/65. These are control outside the large d bound, not new extremal records. Also 1,225 exact local (d,s) inclusion-exclusion checks to d=100 and 70 exact integer power checks for d from 1024 to 10^6 and k=3..100 varied. All passed. Direct enumeration does not validate the full infinite theorem by itself; theorem is the hand argument above.

Replay with Node/V8: wrap the following source as function body (`console.log(Function(source)())`) or simply use the tools function evaluator. Source:
```js
function gcd(a,b){while(b){[a,b]=[b,a%b]}return a<0n?-a:a}
function F(n,d=1n){n=BigInt(n);d=BigInt(d);let g=gcd(n,d);return [n/g,d/g]}
function add(a,b){return F(a[0]*b[1]+b[0]*a[1],a[1]*b[1])}
function sub(a,b){return add(a,[-b[0],b[1]])}
function mul(a,b){return F(a[0]*b[0],a[1]*b[1])}
function le(a,b){return a[0]*b[1]<=b[0]*a[1]}
function H(n){let h=F(0);for(let i=1;i<=n;i++)h=add(h,F(1,i));return h}
function fact(n){let f=1n;for(let i=2;i<=n;i++)f*=BigInt(i);return f}
function bin(n,k){return fact(n)/fact(k)/fact(n-k)}
function avoid(d,s){let N=0n,T=F(0);for(let j=0;j<=s;j++){let q=bin(s,j)*fact(d-j)*BigInt(j%2?-1:1);N+=q;T=add(T,mul(F(q),H(d-j)))}if(T[1]!==1n)throw 'nonintegral';return [N,T[0]]}
function direct(d,s,k){let n=d*k,adj=Array.from({length:n},(_,i)=>{let b=Math.floor(i/d),v=i%d,r=Array.from({length:d},(_,j)=>b*d+j);if(v<s){r.splice(s+v,1);r.push(((b+1)%k)*d+s+v)}return r});let ins=Array(n).fill(0);for(let row of adj)for(let j of row)ins[j]++;if(ins.some(v=>v!==d)||adj.some(r=>r.length!==d))throw 'degree';let p=Array(n),used=Array(n).fill(false),N=Array(s+1).fill(0n),T=N.slice();function rec(i,a){if(i===n){let seen=Array(n).fill(false),c=0;for(let j=0;j<n;j++)if(!seen[j]){c++;for(let v=j;!seen[v];v=p[v])seen[v]=true}N[a]++;T[a]+=BigInt(c);return;}for(let j of adj[i])if(!used[j]){used[j]=true;p[i]=j;rec(i+1,a+(i<d&&j>=d?1:0));used[j]=false}}rec(0,0);return [N,T]}
let controls=[],total=0n;
for(let d=2;d<=5;d++)for(let s=1;s<=Math.floor(d/2);s++)for(let k=2;k<=3;k++){
let [N,T]=direct(d,s,k);let [N0,T0]=avoid(d,s);if(N[0]!==N0**BigInt(k)||T[0]!==BigInt(k)*T0*N0**BigInt(k-1))throw 'zero';for(let a=1;a<=s;a++){if(N[a]>(bin(s,a)*fact(d-a))**BigInt(k))throw 'upper';if(N[a]&&!le(mul(F(k),sub(H(d),F(2*a))),F(T[a],N[a])))throw 'lower'}let count=N.reduce((a,b)=>a+b),sum=T.reduce((a,b)=>a+b);total+=count;controls.push({d,s,k,N:N.map(String),T:T.map(String),excess:sub(F(sum,count),mul(F(k),H(d))).map(String).join('/')})}
let local=0;for(let d=4;d<=100;d++)for(let s=1;s<=Math.floor(d/4);s++){let [N,T]=avoid(d,s);if(!le(add(H(d),F(s,2*d*d)),F(T,N)))throw 'gain';local++}

let large=0;for(let d of [1024,1025,2048,4096,10000,100000,1000000])for(let k of [3,4,5,6,8,10,20,32,64,100]){
 let D=BigInt(d),K=BigInt(k),lo=0n,hi=D/16n+1n;while(hi-lo>1n){let m=(lo+hi)/2n;if((16n*m)**(K-1n)<=D**(K-2n))lo=m;else hi=m}
 let s=lo;if(!s||16n*s>D)throw 's';if((32n*s)**(K-1n)<D**(K-2n))throw 'floor';if(12n*D*D*(2n*s)**K>s*D**K)throw 'cross penalty';large++;
}
return {controls,total:String(total),local,large};
```
Exact output:
```json
{
  "controls": [
    {
      "d": 2,
      "s": 1,
      "k": 2,
      "N": [
        "1",
        "1"
      ],
      "T": [
        "4",
        "1"
      ],
      "excess": "-1/2"
    },
    {
      "d": 2,
      "s": 1,
      "k": 3,
      "N": [
        "1",
        "1"
      ],
      "T": [
        "6",
        "1"
      ],
      "excess": "-1/1"
    },
    {
      "d": 3,
      "s": 1,
      "k": 2,
      "N": [
        "16",
        "4"
      ],
      "T": [
        "64",
        "8"
      ],
      "excess": "-1/15"
    },
    {
      "d": 3,
      "s": 1,
      "k": 3,
      "N": [
        "64",
        "8"
      ],
      "T": [
        "384",
        "20"
      ],
      "excess": "1/9"
    },
    {
      "d": 4,
      "s": 1,
      "k": 2,
      "N": [
        "324",
        "36"
      ],
      "T": [
        "1404",
        "96"
      ],
      "excess": "0/1"
    },
    {
      "d": 4,
      "s": 1,
      "k": 3,
      "N": [
        "5832",
        "216"
      ],
      "T": [
        "37908",
        "756"
      ],
      "excess": "1/7"
    },
    {
      "d": 4,
      "s": 2,
      "k": 2,
      "N": [
        "196",
        "104",
        "4"
      ],
      "T": [
        "868",
        "288",
        "6"
      ],
      "excess": "-157/456"
    },
    {
      "d": 4,
      "s": 2,
      "k": 3,
      "N": [
        "2744",
        "992",
        "8"
      ],
      "T": [
        "18228",
        "3680",
        "12"
      ],
      "excess": "-185/468"
    },
    {
      "d": 5,
      "s": 1,
      "k": 2,
      "N": [
        "9216",
        "576"
      ],
      "T": [
        "43008",
        "1824"
      ],
      "excess": "1/85"
    },
    {
      "d": 5,
      "s": 1,
      "k": 3,
      "N": [
        "884736",
        "13824"
      ],
      "T": [
        "6193152",
        "58752"
      ],
      "excess": "7/65"
    },
    {
      "d": 5,
      "s": 2,
      "k": 2,
      "N": [
        "6084",
        "1800",
        "36"
      ],
      "T": [
        "28860",
        "5808",
        "78"
      ],
      "excess": "-79/440"
    },
    {
      "d": 5,
      "s": 2,
      "k": 3,
      "N": [
        "474552",
        "73872",
        "216"
      ],
      "T": [
        "3376620",
        "322056",
        "540"
      ],
      "excess": "-273/2540"
    }
  ],
  "total": "1475464",
  "local": 1225,
  "large": 70
}
```



## Prior-work and claim scope
Gajjala Theorem9 and Sec6 explicitly derive (6+o(1))/d² for two blocks and Ω(k/d²); construction here has lower k/256*d^(-1-1/(k-1)), k≥3,d≥1024; original conjecture already false, true optimum unknown. Conference abstract confirmed; exact comparison preprint section6.

True extremal value and historical firstness unconfirmed; no claim to original conjecture or undirected graphs.
