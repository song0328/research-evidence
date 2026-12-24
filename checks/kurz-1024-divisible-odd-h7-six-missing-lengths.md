# Root audit: all six missing h=7, Δ=1024 base lengths

The current primary source, Sascha Kurz, arXiv:2611.41770v2, https://arxiv.org/abs/2611.41770v2, Remark E.2 (p62), lists 5·2^(h+3)+34,+38 and 5·2^(h+3)+33+2d+4e open in the binary j3 family. At h7 these are precisely 5153,5154,5155,5157,5158,5159. Four odd lengths are explicit constructions below; two even lengths follow repetition of the previously root-audited odd h7 Δ512 codes. All 19 generators of the necessary semigroup are then realized, using the other published constructions. No all-h or absolute priority claim. Prior restriction from F4 cannot apply at odd h=7.

Root independently decoded the ten exact remote basis components from commit 41c600b92868dd59c8e985cf3a0ee2007e8b14c6, which match frozen inputs. For each of four assembled actual codes, checked every coordinate has seven independent binary basis masks, evaluated the exact Walsh transform of all 128-point subspaces and calculated all 131072 word weights; zero bad weights. An independently written literal parity check on 4096 deterministic words per code matched exactly. Thus 524288 all-word Walsh checks plus 16384 direct samples; author independent annihilator method all words agrees. Binary rank17, minimum1024. 
```json
[
  {
    "d": 0,
    "e": 0,
    "length": 5153,
    "hist": {
      "0": 1,
      "1024": 31,
      "2048": 96,
      "3072": 128,
      "4096": 256,
      "5120": 130560
    },
    "bad": 0,
    "mismatch": 0,
    "directSample": 4096,
    "rank": 17
  },
  {
    "d": 1,
    "e": 0,
    "length": 5155,
    "hist": {
      "0": 1,
      "1024": 1,
      "2048": 30,
      "3072": 96,
      "4096": 384,
      "5120": 130560
    },
    "bad": 0,
    "mismatch": 0,
    "directSample": 4096,
    "rank": 17
  },
  {
    "d": 0,
    "e": 1,
    "length": 5157,
    "hist": {
      "0": 1,
      "1024": 3,
      "2048": 28,
      "3072": 96,
      "4096": 128,
      "5120": 130816
    },
    "bad": 0,
    "mismatch": 0,
    "directSample": 4096,
    "rank": 17
  },
  {
    "d": 1,
    "e": 1,
    "length": 5159,
    "hist": {
      "0": 1,
      "1024": 1,
      "2048": 2,
      "3072": 28,
      "4096": 96,
      "5120": 130944
    },
    "bad": 0,
    "mismatch": 0,
    "directSample": 4096,
    "rank": 17
  }
]
[
  {
    "name": "shared-a",
    "sha": "37f4433eda3905e743e294c74a0631cc1cc022d7",
    "exact": true
  },
  {
    "name": "shared-b",
    "sha": "3c51ef5b9a584630e89820b2373c75b55ad75bae",
    "exact": true
  },
  {
    "name": "shared-c",
    "sha": "b343ae9b35cdf479f1b5d95f0bbe9c06c59613d8",
    "exact": true
  },
  {
    "name": "shared-d",
    "sha": "078aaa494d21a701ce03d808db9e2c12ccb2dd3e",
    "exact": true
  },
  {
    "name": "tcones",
    "sha": "3313af8d959ac0a8e2e2aeddad3f582fcf2ac91a",
    "exact": true
  },
  {
    "name": "pcones",
    "sha": "2e0b949913b14006a743858d0148e96cab42a611",
    "exact": true
  },
  {
    "name": "local0",
    "sha": "3353588a55104ca4301f802004634bb4cc3fb8ea",
    "exact": true
  },
  {
    "name": "local1",
    "sha": "55a31d53874f4767c86f0f41ce2fae526644cf63",
    "exact": true
  },
  {
    "name": "dgraphs",
    "sha": "3e436456886c72b66d8025e5991cb44ddb7e9f4b",
    "exact": true
  },
  {
    "name": "egraphs",
    "sha": "138e3bb0305f3a49bee8d8c56e6fc89530fe1081",
    "exact": true
  }
]
```
Scope: complete fixed parameter classification; no general or priority claim.

## Construction and author independent checker
# Complete binary h7,j3 missing odd lengths by dual plane partition
2026-12-24. Genuine open neighboring odd h=7 after h6 prior correction and h7 j2 exact solution. Primary Kurz Divisible additive codes arXiv:2611.41770v2 https://arxiv.org/pdf/2611.41770, Remark E.2 (explicit open binary j3 g1 family), Prop5.24 and proof Appendix B.6. q2,h7,Δ=2^(h+3)=1024. This constructs four odd lengths5153,5155,5157,5159; even5154/5158 follow doubling actual previously verified h7 j2 codes. No global other h claim. No remote writes.

## Change type and dual transfer
Use h=7 throughout (2^h=128), V=S17 chamber low-bit spaces Si in F2^17. Source Prop5.24 g0 type:
χV+2dχ_{S16}+4eχ_{S15}+128χ_{S10}+(1−d)256χ_{S9}+(1−e)512χ_{S8}+4096χ_{S5}, d,e∈{0,1}.
Replace last term 4096χ_{S5} by32χ_{S12}. Difference mass 32(2^12−1)−4096(2^5−1)=4064=32·127, adding32 to old lengths5Δ+1+2d+4e. Both old and new terms are 2^16-divisible point multisets (2^{12−1}·32=2^16,2^{5−1}·4096=2^16), so target new type also 2^16-divisible. Need exact partition into 7D subspaces.
Let H=S10,E=S9,B=S8,D'=S12. First partition V\H by lifted GF1024 graphs from outer dim7 to H10, 1024 blocks. If d1 add2 copies graph partition S16\E (512 each); if e1 add4 copies S15\B (256 each). 
For D'\H: choose 5-spread of H=F32², 33 five-spaces including L0=S5. For each of other32 L, graph partition D'\H through L: outer dim2, H/L dim5, 32 graphs via scalar multiplication GF32 and add L, gives exactly χ_{D'}−χ_H+32χ_L. Summing over32 L gives 32χ_{D'}−32χ_{L0}. Original type residual after removing these 1024 blocks and above outer graphs is 
M=(129)χ_H+[(1−d)256+2d]χ_E+[(1−e)512+4e]χ_B+32χ_{L0}.
 
For a 7-space X≤H, hat χ_X(z)=128·1_{z∈X^⊥}−1. Let n_M be total mass/127. Thus partition of residual M into 7-spaces equivalent to partition of dual point multiset λ(z)=(hat M(z)+n_M)/128 for z≠0 into 3-spaces (orthogonal complements). Equality at z0 follows mass/count. Direct formula
λ=(17−6d−4e)χ_{H*}+(d?8:1024)χ_P+(e?8:1024)χ_T+8χ_J,
where P=E^⊥ dim1, T=B^⊥ dim2, J=L0^⊥ dim5, P<T<J. Choose S dim4 between T and J. 
When e=0, take four copies all planes through T in H*: 4χ_H+1016χ_T (255 planes each). When d=0, choose line partition of H*/P outside S/P: quotient dim9, residual S/P dim3, layers dim5,7,9 via lifted graphs (8+32+128=168 lines), preimage plane through P gives χ_H−χ_S+168χ_P, take six copies. In all four cases add 7χ_H by Singer orbit of any 3-space in F_{2^10}: 1023 scalar translates, each nonzero point covered7. (Multiplicity allowed; no stabilizer concern.)
Residual dual multiset depends only on d:
d0: 6χ_S+16χ_P+8χ_T+8χ_J. d1: 8(χ_J+χ_T+χ_P). Both explicit small partitions:
- d0, coordinate categories P,T\P,S\T,J\S cardinalities1,2,12,16, needed loads38,22,14,8. Take twice every plane with category counts(1,2,4,0) (3 planes), twice every(1,2,0,4) (4), once every(1,0,2,4) (24), twice every(0,1,6,0) (8). Flag stabilizer transitive on categories, hence each full class uniform loads respectively (3,3,1,0),(4,4,0,1),(24,0,4,6),(0,4,4,0). Sum with stated repeats gives(38,22,14,8). 54 planes total.
- d1, J/T dim3 Fano plane. Choose its seven lines plus one repeated line (8 line families). For each line choose a marked nonzero point l of T (four families P, two each other point). Take all four 3D lifts through l of quotient line via all linear maps line→T/l (2D→1D). Every lift contains l and no other T point; every physical point over each nonzero quotient point on that line occurs twice. Thus 32 planes, T point loads16,8,8; outside load8 above repeated line points (degree4),6 above other four quotient points (degree3). Add two full cones through T for each of those other four quotient points (8 planes), adding8 to each T point and2 to corresponding outside fibers. Total40 planes; P24,T\P16,M\T8 as required. Completely hand construction.
 
## Exact outputs
Full 7D primal block counts and rank17 code verification via actual annihilator enumeration and independent Walsh point sums (all131072 messages each):
d0 e0 length5153, dual3105, common base2048, point mass654431, histogram {0:1,1024:31,2048:96,3072:128,4096:256,5120:130560}.
d1 e0 length5155, dual2083, base2048, mass654685, histogram {0:1,1024:1,2048:30,3072:96,4096:384,5120:130560}.
d0 e1 length5157, dual2085, base2048, mass654939, histogram {0:1,1024:3,2048:28,3072:96,4096:128,5120:130816}.
d1 e1 length5159, dual1063, base2048, mass655193, histogram {0:1,1024:1,2048:2,3072:28,4096:96,5120:130944}.
All badRank=0,badNull=0,pointMismatch=0,badWeight=0,badWalsh=0. Every coordinate surjective rank7. min weight1024, exactly one zero message, dimension17 binary. GF2 fields polynomials x^10+x³+1 (1033),x^9+x⁴+1 (529),x^8+x⁴+x³+x+1 (283),x^7+x+1(131),x^5+x²+1(37),x³+x+1(11): every nonzero multiplication permutes field.

## Complete fixed-parameter length classification
Remark E.2 lists for q2,j3,6<=h<=8 the 19 minimal generators of semigroup of necessary criteria, with precisely layer even5Δ+34/38 and odd5Δ+33+2d+4e open (all other realized by named paper constructions). For h7 Δ1024, all six now realized (two even by repeating actual h7 j2 codes twice, four above). Independently verified necessary semigroup A_2^7(10) minimal generators using exact S2-adic membership for r=l+h−1=16 and [h]n=127n, plus strict counting n>ρ2^h for nonzero residue modΔ; compute Apéry by starting at κ(ρ), increment byΔ until digit leading nonnegative, then greedily irreducible generator list exact. Output max Apéry131071, increments92, 19 bases:
1024,1032,3076,3092,5121,5122,5123,5125,5126,5127,5138,5142,5153,5154,5155,5157,5158,5159,16513.
```js
let h=7,l=10,D=1<<l,r=l+h-1,s=Array.from({length:r+1},(_,i)=>2**(r+1)-2**i);function ok(n){let x=(2**h-1)*n;for(let i=0;i<r;i++)if((x/2**i)%2!=0)x-=s[i];return x>=0&&x%(2**r)==0}let A=[0],iters=0;for(let rho=1;rho<D;rho++){let k=Math.floor(rho*(2**h-1)/D)+1;while(!ok(rho+k*D)){k++;iters++}A.push(rho+k*D)}let candidates=[D,...A.slice(1)].sort((a,b)=>a-b),M=Math.max(...candidates),possible=new Uint8Array(M+1);possible[0]=1;let G=[];for(let n of candidates)if(!possible[n]){G.push(n);for(let x=n;x<=M;x++)if(possible[x-n])possible[x]=1}console.log({M,iters,G})
```
Membership uses published Theorem on homogeneous divisible multisets and necessary counting, exact Apéry sufficient once all minimal generators realized by actual codes. Therefore full faithful additive base length classification at (2,7,1024), not merely isolated witnesses. This does not solve general h or j3 families.


## Raw generated basis arrays, compressed shared components
Each saved hex note has exactly 35 characters per block, seven consecutive unsigned 5-hex-digit bitmasks in F2^17. Decode with str.match(/.{5}/g).map(x=>parseInt(x,16)), group7. Concatenate in this order:
shared-a,b,c,d (1000,1000,1000,71 coordinates =3071);
if e=0 append tcones (1020);
if d=0 append pcones (1008);
append local0 (54) if d=0 else local1 (40);
if d=1 append dgraphs (1024);
if e=1 append egraphs (1024).

## Executed full construction and independent verification source
```js
function gf(a,b,m,p){let r=0;for(let j=0;j<m;j++)if(b>>j&1)r^=a<<j;for(let j=2*m-2;j>=m;j--)if(r>>j&1)r^=p<<(j-m);return r}
let pc=x=>{let n=0;while(x){n++;x&=x-1}return n},dot=(a,b)=>pc(a&b)%2,span=b=>b.reduce((S,x)=>S.concat(S.map(y=>y^x)),[0]),basis=S=>{let B=[],T=new Set([0]);for(let x of S)if(!T.has(x)){B.push(x);for(let y of [...T])T.add(x^y)}return B},orth=(S,n)=>Array.from({length:1<<n},(_,i)=>i).filter(x=>S.every(y=>!dot(x,y))),complement=(B,n)=>{let T=new Set(span(B)),C=[];for(let i=0;i<n;i++){let x=1<<i;if(!T.has(x)){C.push(x);for(let y of [...T])T.add(x^y)}}return C};
function nullBasis(B,n){let rows=B.slice(),p=[];for(let j=0;j<n;j++){let k=rows.findIndex((x,i)=>i>=p.length&&(x>>j&1));if(k<0)continue;let r=p.length;[rows[r],rows[k]]=[rows[k],rows[r]];for(let i=0;i<rows.length;i++)if(i!=r&&(rows[i]>>j&1))rows[i]^=rows[r];p.push(j)}let C=[];for(let j=0;j<n;j++)if(!p.includes(j)){let x=1<<j;for(let i=0;i<p.length;i++)if(rows[i]>>j&1)x|=1<<p[i];C.push(x)}return C}

let fs=[[10,0x409],[9,0x211],[8,0x11b],[7,0x83],[5,0x25],[3,0xb]].map(([m,p])=>[m,p,Array.from({length:(1<<m)-1},(_,i)=>i+1).every(a=>new Set(Array.from({length:1<<m},(_,b)=>gf(a,b,m,p))).size==1<<m)]);if(fs.some(x=>!x[2]))throw Error(JSON.stringify(fs));let base=[];
for(let a=0;a<1024;a++)base.push(Array.from({length:7},(_,i)=>(1<<(10+i))^gf(a,1<<i,10,0x409)));
let Ls=[];for(let a=1;a<32;a++)Ls.push(Array.from({length:5},(_,i)=>(1<<i)|(gf(a,1<<i,5,0x25)<<5)));Ls.push([32,64,128,256,512]);
for(let L of Ls){let C=span(complement(L,10));for(let a=0;a<32;a++)base.push([...L,...Array.from({length:2},(_,i)=>(1<<(10+i))^C[gf(a,1<<i,5,0x25)])])}
let dualT=[256,512],dualP=512,loc=[512,256,128,64,32],embed=x=>loc.reduce((a,z,i)=>a^((x>>i&1)?z:0),0);
let tcones=[];for(let x=1;x<256;x++)for(let k=0;k<4;k++)tcones.push([...dualT,x]);
let qmap=[256,128,64,1,2,4,8,16,32],em=x=>qmap.reduce((a,z,i)=>a^((x>>i&1)?z:0),0),pcones=[];for(let m of [3,5,7])for(let a=0;a<1<<m;a++){let pol={3:0xb,5:0x25,7:0x83}[m],B=[dualP,...Array.from({length:2},(_,i)=>em((1<<(m+i))^gf(a,1<<i,m,pol)))];for(let k=0;k<6;k++)pcones.push(B)}
let singer=Array.from({length:1023},(_,i)=>i+1).map(a=>[gf(a,1,10,0x409),gf(a,2,10,0x409),gf(a,4,10,0x409)]);
let uniq=new Map;for(let a=1;a<32;a++)for(let b=a+1;b<32;b++)for(let c=b+1;c<32;c++)if(c!=(a^b)){let V=[a,b,c,a^b,a^c,b^c,a^b^c].sort((x,y)=>x-y);uniq.set(V.join(","),V)}let local0=[];for(let V of uniq.values()){let v=[V.filter(x=>x==1).length,V.filter(x=>x>1&&x<4).length,V.filter(x=>x>=4&&x<16).length,V.filter(x=>x>=16).length].join(","),r=({"1,2,4,0":2,"1,2,0,4":2,"1,0,2,4":1,"0,1,6,0":2})[v]||0;for(let i=0;i<r;i++)local0.push(basis(V).map(embed))}
let Fano=[];for(let a=1;a<8;a++)for(let b=a+1;b<8;b++){let V=[a,b,a^b].sort((x,y)=>x-y);if(!Fano.some(W=>W.join(",")==V.join(",")))Fano.push(V)}let repeated=Fano[0],local1=[];let lines=[...Fano,repeated];for(let i=0;i<8;i++){let l=i<4?1:i<6?2:3,other=l==1?2:1,[a,b]=basis(lines[i]);for(let f=0;f<4;f++)local1.push([l,(a<<2)^(f&1?other:0),(b<<2)^(f&2?other:0)].map(embed))}for(let x=1;x<8;x++)if(!repeated.includes(x))for(let i=0;i<2;i++)local1.push([1,2,x<<2].map(embed))
let out=[];for(let d of [0,1])for(let e of [0,1]){let dual=[...singer,...(!e?tcones:[]),...(!d?pcones:[]),...(d?local1:local0)],C=base.slice();for(let Y of dual)C.push(nullBasis(Y,10));if(d)for(let a=0;a<512;a++)for(let i=0;i<2;i++)C.push(Array.from({length:7},(_,j)=>(1<<(9+j))^gf(a,1<<j,9,0x211)));if(e)for(let a=0;a<256;a++)for(let i=0;i<4;i++)C.push(Array.from({length:7},(_,j)=>(1<<(8+j))^gf(a,1<<j,8,0x11b)));let counts=Array(131072).fill(0),zero=Array(131072).fill(0),badRank=0,badNull=0;for(let B of C){let S=span(B);if(B.length!=7||new Set(S).size!=128){badRank++;continue}for(let x of S)if(x)counts[x]++;let Z=span(nullBasis(B,17));if(Z.length!=1024||Z.some(x=>B.some(y=>dot(x,y))))badNull++;for(let z of Z)zero[z]++}let mismatch=0;for(let x=1;x<131072;x++){let want=1+(x<65536?2*d:0)+(x<32768?4*e:0)+(x<1024?128:0)+(x<512?(1-d)*256:0)+(x<256?(1-e)*512:0)+(x<4096?32:0);if(counts[x]!=want)mismatch++}let mass=counts.reduce((a,b)=>a+b,0),F=counts.slice();for(let k=1;k<131072;k*=2)for(let x=0;x<131072;x+=2*k)for(let j=0;j<k;j++){let u=F[x+j],v=F[x+j+k];F[x+j]=u+v;F[x+j+k]=u-v}let badWeight=0,badWalsh=0,hist={};for(let z=0;z<131072;z++){let w=C.length-zero[z];hist[w]=(hist[w]||0)+1;if(w%1024)badWeight++;if(w!=(mass-F[z])/128)badWalsh++}let r={d,e,n:C.length,dual:dual.length,base:base.length,badRank,badNull,mismatch,mass,badWeight,badWalsh,hist};out.push(r)}console.log({fields:fs,tcones:tcones.length,pcones:pcones.length,singer:singer.length,local0:local0.length,local1:local1.length,out})
```
Source exact outputs in preceding section. No remote write/contact.
