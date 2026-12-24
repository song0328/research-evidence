# Root-independent verification: two further open lengths 2577 and 2579

Primary: Sascha Kurz, Divisible additive codes, arXiv:2611.41770v2, https://arxiv.org/abs/2611.41770v2. Corollary 5.18 (q=2,h=7,j=2) gives necessary base lengths 512,516,1538,1546,2561,2563,2569,2571,2577,2579,16513. Remark E.2 explicitly leaves the f=2 members open for these parameters; other base lengths realized by paper. The two new codes close this fixed parameter, not all remaining open lengths. Priority unconfirmed.

## Independent raw verification
Decoded common 2067 actual rank-7 coordinate bases with 510 or 512 extra coordinates in F2^16. Root direct parity loop evaluated all 65,536 message vectors for each code. An independent exact Walsh transform of all 128-point coordinate subspace indicators gives the identical weight for every vector. No rank, divisibility or cross-check violation. Exactly one zero word and min nonzero 512. The basis arrays were independently replayed exactly. Results:
```json
[
  {
    "n": 2577,
    "weightHist": {
      "0": 1,
      "512": 7,
      "1536": 120,
      "2048": 128,
      "2560": 65280
    },
    "bad": 0,
    "mismatch": 0,
    "rankAll": 7,
    "rankMessage": 16
  },
  {
    "n": 2579,
    "weightHist": {
      "0": 1,
      "512": 1,
      "1024": 6,
      "2048": 120,
      "2560": 65408
    },
    "bad": 0,
    "mismatch": 0,
    "rankAll": 7,
    "rankMessage": 16
  }
]
[
  {
    "file": "common-a",
    "sha": "3bbf75601a57bedd7b1a5cc021e688a9a447e92c",
    "exact": true
  },
  {
    "file": "common-b",
    "sha": "bf80a5d55b05af8d2349ea6d31cc1b1c2b6e4e60",
    "exact": true
  },
  {
    "file": "common-c",
    "sha": "b973aedf6a7ab4bf8c86ef3d76fdf4161e6af02a",
    "exact": true
  },
  {
    "file": "extra2577",
    "sha": "cb4cb790a9558b6ed32bcdd41e5711fe92384d81",
    "exact": true
  },
  {
    "file": "extra2579",
    "sha": "d89d4ac6ff7080c6c68339facbfe043589879997",
    "exact": true
  }
]
```
Scope: two open existence questions and fixed parameter classification. No historical priority or physical performance claim.

## Construction and independent author checks
# Exact faithful additive lengths2577 and2579 for (q,h,Δ)=(2,7,512)
2026-12-24. Next genuine open neighboring parameter after independently verified h6. Public primary Sascha Kurz, Divisible additive codes arXiv:2611.41770v2 https://arxiv.org/pdf/2611.41770, Corollary5.18, Subsection5.3, Propositions B.5/B.6, Remark E.2. Remark E.2 explicitly leaves j=2 layer0 f=2 generators open for h>5. Here q2,h7,j2 yields two such lengths2577/2579. No general h8 or all parameters conclusion. No remote work.

## Norm lift and hand packing
B*=F2^8, identify with F4^4, x=(c,u,v,t), encode c+4u+16v+64t where F4 binary polynomial x²+x+1, ω=2. n(a,b)=a²+ab+ωb² anisotropic (norm from F16 to F4). For all16 a,b∈F4 take W_ab: c+va+ub+t n(a,b)=0; dimension6 binary. For t0: central C={(c,0,0,0): c≠0} has W multiplicity0, other60 H=t0 points multiplicity4. For each of three nonzero t layers, normalize slopes s=(u/t,v/t) and intercept c/t; completing square gives W multiplicity1 on graph c=t n(s), 5 on other48. Hence residual capacity 11−2c_W: 11 on C (3),3 on H\C (60),9 on graph X (48, union16 F4-lines),1 on other outside points (144).
Prop B.6 q2,h7,b1: cap11, 16 W_j codim2, β=129 packets. Weight2 line packets and weight1 punctured-plane packets as follows:
1) Each of16 F4-lines X contributes its three nonzero binary points, repeat four times as weight2 line. 64 packets, gives load8 at every graph outside point.
2) Partition all192 outside points into32 punctured planes. Fix d=1 central H vector. Quotient H/<d> identified with F2^5, use section x↦2x as integer ID. Let f multiply by 2 in GF32 (polynomial x^5+x²+1); f and I+f both invertible. For x=0..31, set a=64+2x, b=128+2 f(x). Plane span{d,a,b}, mark d, remaining six points {a,a⊕d,b,b⊕d,a⊕b,a⊕b⊕d}. They cover every outside point exactly once because x,f(x),x⊕f(x) are permutations on quotient in three t layers.
3) In H, partition H\C into20 F4-lines (weight2 line packets). Repeat central C weight2 five times. Load2 on60 noncentral H,10 on central. Then identify H=F2^6=F8², low3 bits first field, high3 bits second, field x³+x+1. Plane spread S={x in low3}, graphs {(x,a x)} for a∈F8 nonzero, vertical {(0,y)}. S contains C. Other eight planes disjoint S (hence C), pairwise disjoint; puncture one point in each, add weight1, covering48 noncentral points one more time. Total H packets20+5+8=33.
Thus total129 packets: lines64+20+5=89, punctured32+8=40. All 192 outside saturated; central slack1 each,12 noncentral H points slack1 (four in S\C, eight marks). All255 loads10 (15 points) or11 (240); total2790. Raw exact closure for every16 W and129 packets, errors0, maximum11. Hence B.6 hypothesis for a0 and a1. Length formula 2*2^(h+3)+2^(h+2)+16+2a+1 gives2577 and2579. Repetitions allowed in projective system multiset, source proof B.6 explicitly counts each unit; all coordinate subspaces faithful.

## Standalone packet checker (executed)
```js
let gf=(a,b,m,p)=>{let r=0;for(let j=0;j<m;j++)if(b>>j&1)r^=a<<j;for(let j=2*m-2;j>=m;j--)if(r>>j&1)r^=p<<(j-m);return r},f=(a,b)=>gf(a,b,2,7),N=(u,v)=>f(u,u)^f(u,v)^f(2,f(v,v)),enc=(c,u,v,t)=>c|(u<<2)|(v<<4)|(t<<6),dec=x=>[x&3,(x>>2)&3,(x>>4)&3,(x>>6)&3],W=[];for(let a=0;a<4;a++)for(let b=0;b<4;b++){let S=[];for(let x=1;x<256;x++){let[c,u,v,t]=dec(x);if((c^f(v,a)^f(u,b)^f(t,N(a,b)))==0)S.push(x)}W.push(S)}let P=[];for(let u=0;u<4;u++)for(let v=0;v<4;v++){let S=[1,2,3].map(t=>enc(f(t,N(u,v)),f(t,u),f(t,v),t));for(let k=0;k<4;k++)P.push({w:2,S})}for(let x=0;x<32;x++){let y=gf(2,x,5,0x25),a=64|(x<<1),b=128|(y<<1);P.push({w:1,S:[a,a^1,b,b^1,a^b,a^b^1]})}let seen=new Set;for(let x=4;x<64;x++){if(seen.has(x))continue;let[c,u,v,t]=dec(x),S=[1,2,3].map(a=>enc(f(a,c),f(a,u),f(a,v),0));for(let y of S)seen.add(y);P.push({w:2,S})}for(let i=0;i<5;i++)P.push({w:2,S:[1,2,3]});let spread=[];for(let a=1;a<8;a++)spread.push(Array.from({length:7},(_,i)=>{let x=i+1;return x|(gf(a,x,3,0xb)<<3)}));spread.push([8,16,24,32,40,48,56]);for(let S of spread)P.push({w:1,S:S.slice(1)});let err=[];for(let S of W){let T=[0,...S];if(T.length!=64||!T.every(x=>T.every(y=>T.includes(x^y))))err.push("W")}for(let {S,w} of P){if(w==2){if(S.length!=3||(S[0]^S[1]^S[2]))err.push("L")}else{let q=S.reduce((a,b)=>a^b,0),T=[0,...S,q];if(T.length!=8||q==0||S.includes(q)||new Set(T).size!=8||!T.every(x=>T.every(y=>T.includes(x^y))))err.push("P")}}let loads=Array.from({length:255},(_,i)=>{let x=i+1;return 2*W.filter(S=>S.includes(x)).length+P.reduce((a,p)=>a+(p.S.includes(x)?p.w:0),0)});console.log({W:W.length,packets:P.length,lines:P.filter(p=>p.w==2).length,planes:P.filter(p=>p.w==1).length,errors:err,loadHist:loads.reduce((a,x)=>(a[x]=(a[x]||0)+1,a),{}),sum:loads.reduce((a,b)=>a+b,0),slack:loads.map((x,i)=>x==10?i+1:0).filter(Boolean),max:Math.max(...loads)})
```
Actual output W16,packets129,lines89,planes40,errors[],loadHist{10:15,11:240},sum2790,slack[1,2,3,4,5,6,7,8,9,17,25,33,41,49,57], max11.

## Actual full faithful additive codes, independent validation
V=F2^16, B low8 bits, E low9, D low13, F low15. Type χV+2aχF+128χE+256(1−a)χB+16χD. Lifted graph partitions as previous h6 independent construction, now GF512 x^9+x^4+1 for V\E (512 blocks), GF64 x^6+x+1 on B/L (16×64 graphs from outer dimension5), packet units 129×4 (same affine pair proof), 15 slack hyperplanes. Common2067 blocks; a0 extra510 (two each hyperplane of B), a1 extra512 graphs F\B from GF256. All field nonzero multiplication maps permutations tested. Basis masks files:
Concatenate common a,b,c with appropriate extra to get actual seven independent basis bitmasks per block in F2^16. Verify rank7, actual point multiplicity all65535 nonzero masks, enumerate each block's annihilator dimension9 (512 points) directly via elimination, count zero coordinates for all65536 messages, independent full FWHT on point counts. 
Exact output:
2577: badRank0,badNull0,pointMismatch0,mass327279, weights{0:1,512:7,1536:120,2048:128,2560:65280}, badWeight0,badWalsh0.
2579: badRank0,badNull0,pointMismatch0,mass327533, weights{0:1,512:1,1024:6,2048:120,2560:65408}, badWeight0,badWalsh0.
Thus actual rank16 faithful F2-additive codes over F128, min Hamming weight512, all weights divisible512. 
Published Cor5.18 q2 h7 j2 necessary minimal generators {512,516,1538,1546,2561,2563,2569,2571,2577,2579,16513}. Remark E.2 states layer i>=1 and layer0 f<=1 lengths, initial three standard constructions; only f2 pair open for h>5. This resolves fixed parameter entire base-length set conditional on primary theorem and other constructions, not h8.

## Exact boundary: no higher-dimensional norm-frame extension
Take arbitrary p_t:F4²→F4 linear in binary t∈F2^m and W_ab={c+va+ub+p_t(a,b)=0}, all16 a,b. Require W multiplicity <=5 (necessary under cap11). For each fixed nonzero t, for every slope (u,v) (16 choices), four intercept agreement counts n_c sum16, each≤5. Total over slopes and c of binom(n_c,2) equals binom(16,2)*4=480: each distinct two input points supplies one nontrivial linear equation on slopes with4 solutions. Per slope maximum with cap5 is30, unique histogram5,5,5,1 (convexity; fill to cap). Hence all slopes have exactly this shape. For any fixed nonzero trace character λ on F4, Walsh sum across 16 input points of λ·p_t plus affine slope is ±4 (5 uniform each intercept minus4 at one), i.e. every scalar F2 component bent. F4-linear slopes via trace cover all binary linear input forms. Because t↦p_t linear, choosing a basis of t yields vectorial bent map F:F2^4→F2^m after fixed nonzero trace. If m>=3, restrict three components; all seven nonzero linear combinations bent, their zero-frequency sums±4. Fiber cardinality by character inversion (16+4*sum seven signs)/8 noninteger. Contradiction. Thus full 16 affine-form norm-frame cannot work for t dim≥3 (h≥8). This is a scoped method impossibility, not B.6 general candidate exclusion or length impossibility. 

## Executable full generator and verifier source (executed)
Continue packet checker with W,P arrays. The following helper names may replace previous gf declaration in separate cell; define as below. Independently generates all basis arrays and validates all points/messages.
```js
function gf(a,b,m,p){let r=0;for(let j=0;j<m;j++)if(b>>j&1)r^=a<<j;for(let j=2*m-2;j>=m;j--)if(r>>j&1)r^=p<<(j-m);return r}
let pc=x=>{let n=0;while(x){n++;x&=x-1}return n},dot=(a,b)=>pc(a&b)%2,span=b=>b.reduce((S,x)=>S.concat(S.map(y=>y^x)),[0]),basis=S=>{let B=[],T=new Set([0]);for(let x of S)if(!T.has(x)){B.push(x);for(let y of [...T])T.add(x^y)}return B},orth=(S,n)=>Array.from({length:1<<n},(_,i)=>i).filter(x=>S.every(y=>!dot(x,y))),complement=(B,n)=>{let T=new Set(span(B)),C=[];for(let i=0;i<n;i++){let x=1<<i;if(!T.has(x)){C.push(x);for(let y of [...T])T.add(x^y)}}return C};
function nullBasis(B,n){let rows=B.slice(),p=[];for(let j=0;j<n;j++){let k=rows.findIndex((x,i)=>i>=p.length&&(x>>j&1));if(k<0)continue;let r=p.length;[rows[r],rows[k]]=[rows[k],rows[r]];for(let i=0;i<rows.length;i++)if(i!=r&&(rows[i]>>j&1))rows[i]^=rows[r];p.push(j)}let C=[];for(let j=0;j<n;j++)if(!p.includes(j)){let x=1<<j;for(let i=0;i<p.length;i++)if(rows[i]>>j&1)x|=1<<p[i];C.push(x)}return C}

let fs=[[9,0x211],[8,0x11b],[6,0x43]].map(([m,p])=>[m,p,Array.from({length:(1<<m)-1},(_,i)=>i+1).every(a=>new Set(Array.from({length:1<<m},(_,b)=>gf(a,b,m,p))).size==1<<m)]);if(fs.some(x=>!x[2]))throw Error(JSON.stringify(fs));let common=[];for(let a=0;a<512;a++)common.push(Array.from({length:7},(_,j)=>(1<<(9+j))^gf(a,1<<j,9,0x211)));for(let Wj of W){let L=basis(orth(Wj,8)),C=complement(L,8),A=span(C);if(L.length!=2||C.length!=6)throw Error("line");for(let a=0;a<64;a++)common.push([...L,...Array.from({length:5},(_,j)=>(1<<(8+j))^A[gf(a,1<<j,6,0x43)])])}
for(let packet of P){let S=packet.S;if(packet.w==2){let X=basis(orth(S,8)),C=complement(X,8);if(X.length!=6||C.length!=2)throw Error("line pkt");for(let y of span(C))common.push([...X,256^y])}else{let mark=S.reduce((a,b)=>a^b,0),pi=basis([...S,mark]),K=basis(orth(pi,8)),C=complement(K,8),sec=Array(8);for(let y of span(C)){let q=pi.reduce((v,z,i)=>v|(dot(y,z)<<i),0);sec[q]=y}if(pi.length!=3||K.length!=5||new Set(sec).size!=8)throw Error("plane pkt");let m=Array.from({length:8},(_,i)=>i).find(i=>pi.reduce((a,z,j)=>a^((i>>j&1)?z:0),0)==mark),hb=basis(Array.from({length:8},(_,i)=>i).filter(x=>!dot(x,m))),e=Array.from({length:8},(_,i)=>i).find(x=>dot(x,m));for(let i=0;i<4;i++){let x=(i&1?hb[0]:0)^(i&2?hb[1]:0),Ax=(i&1?hb[1]:0)^(i&2?hb[0]^hb[1]:0),y=e^Ax;common.push([...K,sec[x^y],256^sec[x]])}}}
let ell=Array.from({length:256},(_,x)=>2*W.filter(S=>S.includes(x)).length+P.reduce((a,p)=>a+(p.S.includes(x)?p.w:0),0));for(let x=1;x<256;x++)for(let i=ell[x];i<11;i++)common.push(basis(orth([x],8)));
let out=[];for(let a of [0,1]){let C=common.slice();if(!a){for(let x=1;x<256;x++)for(let k=0;k<2;k++)C.push(basis(orth([x],8)))}else{for(let x=0;x<256;x++)for(let k=0;k<2;k++)C.push(Array.from({length:7},(_,i)=>(1<<(8+i))^gf(x,1<<i,8,0x11b)))}let c=Array(65536).fill(0),zero=Array(65536).fill(0),badRank=0,badNull=0;for(let B of C){let S=span(B);if(B.length!=7||new Set(S).size!=128){badRank++;continue}for(let x of S)if(x)c[x]++;let Z=span(nullBasis(B,16));if(Z.length!=512||Z.some(x=>B.some(y=>dot(x,y))))badNull++;for(let z of Z)zero[z]++}let mismatch=0;for(let x=1;x<65536;x++){let want=1+(a&&x<32768?2:0)+(x<512?128:0)+(!a&&x<256?256:0)+(x<8192?16:0);if(c[x]!=want)mismatch++}let mass=c.reduce((a,b)=>a+b,0),F=c.slice();for(let k=1;k<65536;k*=2)for(let x=0;x<65536;x+=2*k)for(let j=0;j<k;j++){let u=F[x+j],v=F[x+j+k];F[x+j]=u+v;F[x+j+k]=u-v}let hist={},badWeight=0,badWalsh=0;for(let z=0;z<65536;z++){let w=C.length-zero[z];hist[w]=(hist[w]||0)+1;if(w%512)badWeight++;if(w!=(mass-F[z])/128)badWalsh++}out.push({a,length:C.length,badRank,badNull,pointMismatch:mismatch,mass,hist,badWeight,badWalsh})}console.log({fs,common:common.length,out})
```
Exact checks fields [9,529,true],[8,283,true],[6,67,true], common2067. Output both codes as in preceding section. Priority targeted searches exact "2577" "2579" "divisible additive" Kurz, "512-divisible" TrureTuring aiXiv, and h7 B.6 solution returned no relevant same-result proof, apart from general open-problem archives/unrelated numbers. Primary v2 Remark E.2 remains strongest direct evidence. No absolute firstness claimed.
