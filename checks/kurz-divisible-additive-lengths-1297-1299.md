# Root-independent construction audit: two missing faithful 256-divisible additive codes

## Correction / prior consequence (2026-12-24 14:37 KST)
Although the paper labels 1297 and 1299 open, its own Theorem 5.13 already implies their existence by restriction of scalars. With q=4 and h=3, its faithful additive code has alphabet F_(4^3)=F64, divisibility 4^4=256 and length 4^5+4^4+4^2+c=1296+c; c=1,3 gives 1297,1299. Such an F4-linear code is automatically F2-linear and its full coordinate image, Hamming weights and divisibility do not change. The source definition in Section 2 does not require the largest scalar field. Hence no novelty claim for bare existence or for closing this parameter by new existence: it is a consequence of prior published theorem. The explicit norm packing and independently verified alternative constructions below remain valid; they should be interpreted as alternative proof/construction, not the first proof of these lengths. The odd h=7 case (lengths2577 and2579) is not implied by this F4 restriction and was separately constructed. Source: https://arxiv.org/pdf/2611.41770, Sections 2 and Theorem 5.13, pp.23–24.


Primary source Sascha Kurz, Divisible additive codes, arXiv:2611.41770v2 (revised 2026-12-04), https://arxiv.org/abs/2611.41770v2. The paper's Open problems (p.2), Subsection 5.3 (p.29), and Proposition B.6 discussion (p.51) explicitly identify lengths 1297 and 1299 for q=2, h=6, Delta=256 as open. No identical solution located in targeted search; priority not guaranteed. Corollary 5.18 formula applied with q=2,h=6,j=2 gives base lengths {256,260,770,778,1281,1283,1289,1291,1297,1299,4161}; Subsec5.3 states only the two questioned lengths are unrealized. These witnesses combined with the source's necessary classification and its remaining constructions settle this fixed parameter, not the full paper's open questions.

## Independent verification
Root directly evaluated the 1297 and 1299 lists of six basis masks over F2^14, not relying on the norm construction or B.6. All coordinate bases rank6; enumerate all 2^14 message vectors via a separate parity loop, and independently compare the complete Walsh-Hadamard transform of summed subspace indicators (zero coordinate count = transformed sum /64). Both methods give exactly the same 32,768 codeword weights (0 mismatches). Single zero word per code => binary dimension14. All other weights divisible by256, minimum256. Coordinate maps surject onto F2^6, equivalently additive coordinates over F64. Both explicit arrays were read back and the independent Walsh transform was repeated, giving:
```json
[
  {
    "sha": "0a1f0ff9e49d986f531a2bb495b5aa63efb89c02",
    "n": 1297,
    "bad": 0,
    "hist": {
      "0": 1,
      "256": 7,
      "768": 56,
      "1024": 64,
      "1280": 16256
    }
  },
  {
    "sha": "68536f73d418e08e554e775ddc49f4ed7ecedf7b",
    "n": 1299,
    "bad": 0,
    "hist": {
      "0": 1,
      "256": 1,
      "512": 6,
      "1024": 56,
      "1280": 16320
    }
  }
]
```

Scope: two explicit open existence questions, fixed parameter classification. No physical coding implementation or historical priority assertion.

## Original constructive derivation
# Solution of Kurz open lengths1297 and1299 by norm-orbit packing
2026-12-24. Public primary: Sascha Kurz, Divisible additive codes, arXiv:2611.41770 https://arxiv.org/pdf/2611.41770, explicit Open Problems p2, Prop B.6 pp50–51 and its proof pp52–53 (PDF lines5344–5370,5583–5643). For (q,h,Δ)=(2,6,256), lengths1297 and1299 are expressly open in this version. Prop B.6 suffices to realize both. No claim other open lengths resolved; no remote writes/contact/publication. Prior direct approach B.5 fails at h6 by paper pair-intersection bound; B.6 h5 found by ILP, h6 explicitly unknown. New construction uses anisotropic norm and additive translation symmetry, no global ILP.

## Exact reduction
B*=F2^7. q2,h6,b1 gives θ=2q²+(q²−1)(q−b)=11, β=(q−b)q^h+b=65 and 2q³=16 subspaces W_j of codim2 (dimension5). Choose β1=54 punctured planes π\{P} weight1 and β−β1=11 lines weight2 (multiset allowed in source proof). Require every nonzero x load ℓ(x)=2·#W_j containing x + #punctured planes containing x + 2·#lines containing x <=11. Total load 16*2*31+65*6=1382, capacity1397 slack15. Then B.6 realizes lengths 2q^(h+3)+q^(h+2)+2q³+aq+b=1024+256+16+2a+1=1297,1299, a0/1.

## Structural choice of W_j
F4={0,1,ω,ω+1}, ω²+ω+1=0. Let n(a,b)=a²+ab+ωb², anisotropic (x²+x+ω irreducible over F4). Coordinates x=(c,u,v,t)∈F4³⊕F2 encode integer c+4u+16v+64t. For each a,b∈F4, W_ab={x:c+va+ub+t n(a,b)=0 in F4}, codim2 because c coefficient1. All16 distinct. For t0, equation affine linear in a,b: when (u,v)=(0,0), c nonzero gives0 W; otherwise4. For t1, completing square gives n(a+u,b+v)=c+n(u,v), so norm-zero gives1 solution, each nonzero norm value5 solutions. Thus c_W(x) distribution 0(3),1(16),4(60),5(48). Residual capacity 11−2c_W: central line C 11 at3; H=t0 noncentral 3 at60; graph X=t1,c=n(u,v) cap9 at16; other three graph translates each cap1 at16. 
Translation action g_{A,B}: (c,u,v,t)↦(c+uB+vA+t n(A,B),u+tA,v+tB,t). Additive group16 (quadratic polar cancellation), linear over F2, preserves capacity. Point orbits: three central points, fifteen four-point slope orbits in H, four sixteen-point graph translates in t1. Slope points organized in five triples of F4 lines in F4². 12 outside punctured-plane packet orbits of size4 cover X9 times, each other graph translate once; each consumes1 in exactly two of the three slope orbits within a triple. Use two inside line orbits size4 on first two triples, three copies of central line, six inside size1 punctured-plane packets consuming1 in one slope orbit and two distinct central points. This leaves each center slack1, three slope orbits slack1 each, all other points saturated. The finite representative list below is sufficient and reproducible without the exploratory orbit generation.
 
## Explicit certificate, packet representatives
Each entry [w,S] is weight w on listed nonzero point IDs S; expand through all16 g_{A,B}, deduplicating within that entry only. Repeated entries are repeated packets (central line appears3 times). w2 means S is a line (three points); w1 means S is all nonzero points of a 3-space except P=⊕_{x∈S}x (six points). The 23 entries:
[[2,[4,8,12]],[2,[16,32,48]],[2,[1,2,3]],[2,[1,2,3]],[2,[1,2,3]],[1,[2,3,4,5,6,7]],[1,[1,3,16,17,18,19]],[1,[1,2,20,21,22,23]],[1,[2,3,40,41,42,43]],[1,[1,3,24,25,26,27]],[1,[1,2,44,45,46,47]],[1,[9,13,82,86,91,95]],[1,[34,50,75,91,105,121]],[1,[20,42,75,95,97,117]],[1,[20,62,75,95,97,117]],[1,[42,62,75,95,97,117]],[1,[24,47,78,86,97,121]],[1,[24,55,78,86,97,121]],[1,[47,55,78,86,97,121]],[1,[28,39,78,82,105,117]],[1,[28,59,79,83,104,116]],[1,[39,59,76,80,107,119]],[1,[28,39,77,81,106,118]]]
Expanded packets count65 (54 punctured planes,11 lines). Raw exact independent check all16 W by direct GF4 equation and each of65 packets by XOR closure, errors0. All127 loads either10 (15 points) or11 (112); slack points [1,2,3,52,53,54,55,56,57,58,59,60,61,62,63]. Sum1382. This explicitly satisfies B.6 for both a. 
```js
const reps=[[2,[4,8,12]],[2,[16,32,48]],[2,[1,2,3]],[2,[1,2,3]],[2,[1,2,3]],[1,[2,3,4,5,6,7]],[1,[1,3,16,17,18,19]],[1,[1,2,20,21,22,23]],[1,[2,3,40,41,42,43]],[1,[1,3,24,25,26,27]],[1,[1,2,44,45,46,47]],[1,[9,13,82,86,91,95]],[1,[34,50,75,91,105,121]],[1,[20,42,75,95,97,117]],[1,[20,62,75,95,97,117]],[1,[42,62,75,95,97,117]],[1,[24,47,78,86,97,121]],[1,[24,55,78,86,97,121]],[1,[47,55,78,86,97,121]],[1,[28,39,78,82,105,117]],[1,[28,59,79,83,104,116]],[1,[39,59,76,80,107,119]],[1,[28,39,77,81,106,118]]];
const mul=(a,b)=>{let r=0;for(let j=0;j<2;j++)if(b>>j&1)r^=a<<j;for(let j=3;j>=2;j--)if(r>>j&1)r^=7<<(j-2);return r},n=(a,b)=>mul(a,a)^mul(a,b)^mul(2,mul(b,b));
const enc=(c,u,v,t)=>c|(u<<2)|(v<<4)|(t<<6),dec=x=>[x&3,x>>2&3,x>>4&3,x>>6];
let W=[];for(let a=0;a<4;a++)for(let b=0;b<4;b++){let S=[];for(let x=1;x<128;x++){let[c,u,v,t]=dec(x);if((c^mul(v,a)^mul(u,b)^(t?n(a,b):0))===0)S.push(x)}W.push(S)}
let P=[];for(let [w,S] of reps){let orb=new Map;for(let A=0;A<4;A++)for(let B=0;B<4;B++){let T=S.map(x=>{let[c,u,v,t]=dec(x);return enc(c^mul(u,B)^mul(v,A)^(t?n(A,B):0),u^(t?A:0),v^(t?B:0),t)}).sort((a,b)=>a-b);orb.set(T.join(","),T)}for(let T of orb.values())P.push({w,S:T})}
let errors=[];for(let S of W){let T=[0,...S];if(T.length!=32||!T.every(x=>T.every(y=>T.includes(x^y))))errors.push("W")}
for(let {w,S} of P){if(w==2){if(S.length!=3||(S[0]^S[1]^S[2]))errors.push("line")}else{let p=S.reduce((a,b)=>a^b,0),T=[0,...S,p];if(S.length!=6||p==0||S.includes(p)||new Set(T).size!=8||!T.every(x=>T.every(y=>T.includes(x^y))))errors.push("plane")}}
let L=Array.from({length:127},(_,i)=>{let x=i+1;return 2*W.filter(S=>S.includes(x)).length+P.reduce((a,p)=>a+(p.S.includes(x)?p.w:0),0)});console.log({W:W.length,packets:P.length,lines:P.filter(p=>p.w==2).length,planes:P.filter(p=>p.w==1).length,errors,loadHist:L.reduce((a,x)=>(a[x]=(a[x]||0)+1,a),{}),sum:L.reduce((a,b)=>a+b,0),slack:L.map((x,i)=>x<11?i+1:0).filter(Boolean)});if(errors.length||W.length!=16||P.length!=65||L.some(x=>x>11))throw Error("invalid")
```
Actual raw output W16 packets65 lines11 planes54 errors[] hist{10:15,11:112} sum1382 slack as above.

## Mechanism and portable certificate connection
Before construction, Fourier slack E=11·1_nonzero−ℓ, P marks multiset, A_z=# W_j^perp lines containing z, D_z=#line/plane packets contained in hyperplane z^perp. For z≠0, hatℓ=64 A_z+8D_z−162+2w_P, so w_E−w_P=−68+32A_z+4D_z. Thus residual slack length15, w_E≡w_P mod4, A_z<=2; any candidate with fewer19 punctured planes impossible from parity support (127−15=112 odd-load points; each punctured plane six). W part dual-line code length48 rank7 min weight22 (and max point multiplicity2), standard code tables [48,7,22] possible but do not supply packing. These exact conditions guided norm construction but did not themselves settle existence. The genuine method transfer is near-saturation into explicit slack profile, then choose norm to make residual capacities a few orbit classes and fill exactly by orbit blocks. Distinct from earlier nested-code theorem.

## Independent actual additive codes (beyond reliance on B.6)
Construct V=F2^14, B low7 bits, E low8, D low11, F low13. Type from B.5 a=0/1,b=1 is χV+2aχF+64χE+128(1−a)χB+16χD. Its exact point masses81711/81837 divided by63 yield1297/1299 blocks. Below explicit partition into 6D spaces (each contributes63 nonzero vectors), using independently checked irreducible fields GF256 x^8+x^4+x^3+x+1, GF128 x^7+x+1, GF32 x^5+x²+1; all nonzero multiplications permute fields.
 
(1) Lifted graph subspaces covering V\E: maps from F2^6 embedded as first six coordinates in GF256 to GF256 given multiplication by all256 scalars, each outer nonzero vector has all E images once. For a1 add two graph partitions F\B analogously GF128 (256 blocks total). For a0 instead add two copies each127 hyperplanes of B (254 blocks, cover B 126 times; combined residual accounting).
(2) For each W_j dual L_j=W_j^perp dimension2 in B, choose complement C dimension5. 32 graphs of arbitrary scalar multiplication F2^4→GF32=C, with L_j included, 6D each, cover D\B exactly once per j and L_j 32 times.
(3) Line packets dual L dimension2: X=L^perp dimension5 in B; four spaces X+span(e7+y) over four coset reps y in B/X cover E\B once and X four times.
Punctured plane π\{P}: work in B/π^perp ≅F2^3 via evaluation on basis of π. P defines nonzero linear form on quotient; choose H0=ker(P) of dim2, e outside. Choose A on H0 sending basis h1→h2,h2→h1+h2, so both A,I+A invertible. Pairs (x,e+A x), x∈H0, partition quotient into four affine lines, directions x+e+Ax precisely four points where P=1. Lift each by including π^perp dim4, one direction section, and e7+section(x): 6D. Thus cover E\B once, and B points with multiplicities prescribed in source proof. For B point Q, contribution of this unit minus sum of packet ℓ in Q^perp equals −2: if Q in π^perp, four memberships−six packet points; otherwise P(Q)=1 gives1 membership−3 packet, P(Q)=0 gives0−2. Line packet analogous: 4 inclusion count minus twice (3 or1 dual points) =−2.
(4) Add 15 hyperplanes of B defined by slack points once each. 
The common part has256+512+260+15=1043 6D spaces. Extra a0 254 or a1 256. Direct actual point count verifies type exactly, so no reliance on unstated source construction.

## Full-code generation and exact verifier, executed V8
Continue previous certificate cell; W holds 16 arrays; P holds65 packets. All masks use bit0 as first coordinate. Codewords are vector labels z in F2^14, each 6-bit additive coordinate evaluates z on six basis vectors; coordinate zero iff z annihilates all6. This defines F2-linear code over F64 by any fixed basis; every coordinate rank6 (faithful).
```js
let pc=x=>{let n=0;while(x){n++;x&=x-1}return n},dot=(a,b)=>pc(a&b)%2,span=b=>b.reduce((S,x)=>S.concat(S.map(y=>y^x)),[0]),basis=S=>{let B=[],T=new Set([0]);for(let x of S)if(!T.has(x)){B.push(x);for(let y of [...T])T.add(x^y)}return B},orth=S=>Array.from({length:128},(_,i)=>i).filter(x=>S.every(y=>!dot(x,y))),complement=(B,n)=>{let T=new Set(span(B)),C=[];for(let i=0;i<n;i++){let x=1<<i;if(!T.has(x)){C.push(x);for(let y of [...T])T.add(x^y)}}return C};
function mulField(a,b,m,p){let out=0;for(let i=0;i<m;i++)if(b>>i&1)out^=a<<i;for(let i=2*m-2;i>=m;i--)if(out>>i&1)out^=p<<(i-m);return out}
let fld=[[8,0x11b],[7,0x83],[5,0x25]].map(([m,p])=>({m,p,pass:Array.from({length:(1<<m)-1},(_,i)=>i+1).every(a=>new Set(Array.from({length:1<<m},(_,b)=>mulField(a,b,m,p))).size==1<<m)}));if(fld.some(x=>!x.pass))throw Error("field");
let common=[];
for(let a=0;a<256;a++)common.push(Array.from({length:6},(_,j)=>(1<<(8+j))^mulField(a,1<<j,8,0x11b)));
for(let Wj of W){let L=basis(orth(Wj)),C=complement(L,7);if(L.length!=2||C.length!=5)throw Error("line quotient");let A=span(C);for(let a=0;a<32;a++)common.push([...L,...Array.from({length:4},(_,j)=>(1<<(7+j))^A[mulField(a,1<<j,5,0x25)])])}
for(let packet of P){let S=packet.S;if(packet.w==2){let X=basis(orth(S)),C=complement(X,7);if(X.length!=5||C.length!=2)throw Error("packet line");for(let y of span(C))common.push([...X,128^y])}else{let mark=S.reduce((a,b)=>a^b,0),pi=basis([...S,mark]),K=basis(orth(pi)),C=complement(K,7),R=span(C),sec=Array(8);for(let y of R){let q=pi.reduce((v,z,i)=>v|(dot(y,z)<<i),0);sec[q]=y}if(pi.length!=3||K.length!=4||new Set(sec).size!=8)throw Error("packet plane");let m=Array.from({length:8},(_,i)=>i).find(i=>pi.reduce((a,z,j)=>a^((i>>j&1)?z:0),0)==mark),H=Array.from({length:8},(_,i)=>i).filter(x=>!dot(x,m)),hb=basis(H),e=Array.from({length:8},(_,i)=>i).find(x=>dot(x,m));let seen=new Set;for(let i=0;i<4;i++){let x=(i&1?hb[0]:0)^(i&2?hb[1]:0),Ax=(i&1?hb[1]:0)^(i&2?hb[0]^hb[1]:0),y=e^Ax,d=x^y;seen.add(x);seen.add(y);common.push([...K,sec[d],128^sec[x]])}if(seen.size!=8)throw Error("pair partition")}}
let ell=Array.from({length:128},(_,x)=>2*W.filter(S=>S.includes(x)).length+P.reduce((a,p)=>a+(p.S.includes(x)?p.w:0),0));for(let x=1;x<128;x++)for(let i=ell[x];i<11;i++)common.push(basis(orth([x])));
let codes=[];for(let a of [0,1]){let C=common.slice();if(a==0){for(let x=1;x<128;x++)for(let j=0;j<2;j++)C.push(basis(orth([x])))}else{for(let x=0;x<128;x++)for(let j=0;j<2;j++)C.push(Array.from({length:6},(_,i)=>(1<<(7+i))^mulField(x,1<<i,7,0x83)))}let counts=Array(16384).fill(0),r=0;for(let B of C){let S=span(B);if(B.length!=6||new Set(S).size!=64){r++;continue}for(let x of S)if(x)counts[x]++}let mismatch=0;for(let x=1;x<16384;x++){let want=1+(a&&x<8192?2:0)+(x<256?64:0)+(!a&&x<128?128:0)+(x<2048?16:0);if(counts[x]!=want)mismatch++}let wh={},bad=0;for(let z=0;z<16384;z++){let weight=0;for(let B of C){if(B.some(x=>dot(x,z)))weight++}wh[weight]=(wh[weight]||0)+1;if(weight%256)bad++}codes.push({a,length:C.length,badRank:r,pointMismatch:mismatch,mass:counts.reduce((a,b)=>a+b,0),weightHist:wh,badWeight:bad})}console.log({fieldTests:fld,common:common.length,codes})
```
Executed output all field checks true, common1043. a0 length1297,badRank0,pointMismatch0, mass81711, weightHist {0:1,256:7,768:56,1024:64,1280:16256}, badWeight0. a1 length1299,badRank0,pointMismatch0,mass81837, weightHist {0:1,256:1,512:6,1024:56,1280:16320}, badWeight0. All16384 original codewords for each verified actual block annihilation (not only aggregate divisibility), exactly one zero so injective rank14. Thus two actual faithful 256-divisible additive codes over F64, min Hamming distance256, complete explicit solution.

## Priority check
Exact searches "1297" "1299" "divisible additive" Kurz; "1297" "1299" "Proposition B.6" proof aiXiv TrureTuring EvidencePress; "1297" "1299" "256-divisible" AIRR Machina Mathematica yielded primary paper/mirrors stating open and Pith reading also explicitly open. Some earlier mirror text has typo q² instead of2q³; official primary PDF latest accessed uses 2q³ and proof consistent. No identical construction seen in search, not an absolute world-first claim. This genuine positive answer is valid independently of whether a parallel group also solved it.

## Complete fixed-parameter base lengths consequence
Primary Corollary5.18 (PDF lines2605–2648) lists minimal generators of necessary semigroup A^h_q(h+j) at j=2,q=2,h=6 (conditions h>=j+3 satisfied): {256,260,770,778,1281,1283,1289,1291,1297,1299,4161}. Subsection5.3 and Remark E.2 explicitly realize all except1297,1299. Our actual codes realize both missing generators. Thus, using published necessary theorem and existing constructions, exact base-length set N_2^{256,6} is the displayed eleven numbers; every positive length is their nonnegative integer sum (juxtaposition of faithful additive codes retains full-rank coordinate maps and divisibility). This closes the entire fixed parameter, not only isolated witnesses. No statement for larger h or other paper open families. Raw arrays can be generated using the construction above.
