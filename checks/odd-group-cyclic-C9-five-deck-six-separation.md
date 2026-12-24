# Cyclic order-nine fifth-deck ambiguity in a finite Abelian group

Original explicit Boolean construction on G=(Z/9)^3×(Z/3)^3. It realizes exact phase quotient H4=C9²,H5=C9,H6=0, with 81 actual same-fourth-deck sets and nine actual same-fifth-deck sets separated by sixth decks. Closest prior: Luke Pebody, *The Reconstructibility of Finite Abelian Groups*, [DOI 10.1017/S0963548303005807](https://doi.org/10.1017/S0963548303005807); related finite multiset reconstruction and Fourier relations, not an assertion of historical priority. Separate from two proper C9→C3 chains and global reconstruction. No physical application claim.

# Actual H4=C9², H5=C9, H6=0 on original G — independent correlated thin gates
Actual order9 cyclic class retained intact through fifth deck, killed at sixth; another independent C9 at fourth killed at fifth. Separate from prior exact H4=H5=C3²,H6=0 and prior single proper C9→C3→0. NOT two proper C9→C3 chains, H5 is cyclic C9 not 3H4. No overall target solved.

## 1. Actual Boolean formula
G=(Z/9)^3×F3³, x∈0..8, y∈0..2. r=(x3−y3) mod3. Gate:
- r0: x1 mod3=0,1,2 corresponds A,C,E.
- r1: x2 mod3=0,1,2 corresponds B,Oh,Oh.
- r2: (x1+x2) mod3=0,1,2 corresponds D,Ov,Ov.
L_A=e1,L_B=e2,L_D=e1+e2,L_C=e3,L_E=e1+2e2+e3 (the exact mod9 lift; physical reduction e1−e2+e3); q_A=q_B=q_C=(0,0),q_D=(0,1),q_E=(1,0).
Primitive gate f=1 iff floor((L·x mod9)/3)+q·(y1,y2)=0 mod3. Oh f=1 iff y3+y1=0; Ov iff y3+y2=0.
For u,v∈Z9, define f_{u,v}: on r2 evaluate f(x−v e1,y), i.e. shift whole r2 block including Ov, preserves r, moves the D line; on E sector evaluate f(x−u e3,y−u e3) (short y3 mod3), preserves r and low x1; elsewhere f. All81 actual Boolean. Primitive high mass9, each O condition average9 over y1 or y2. Base/generator mass6561. All81 same mass by bijective block translations.

## 2. Exact support S199 and unit phases
Positive Fourier convention ζ9^{a·x+3vshort·y}. Let vshort=(v1,v2,v3), u0 unit. For A/B/D all actual primitive frequencies: a=u0 L+3d C, vshort=(u0 q,−d), d∈F3. Counts18 each. For C/E: a=u0 L+3e A+3d C, same short formula, e,d∈F3. Counts54 each. In C, u0 determined by a3+3v3; in E by 5a2 mod9 and also a3+3v3. Primitive support formula follows plane high-digit indicator expansion in long form whose nonzero Fourier multipliers are six units and DC; gate r Fourier gives 3d C with v3=−d, low selector normal own L for A/B/D, A for C/E. In A/B/D overlap of gate frequencies along L is handled by direct fixed low residue: high digit is free high variable, so every unit long coefficient nonzero; D gate is function of x1+x2 alone in xy, so a1=a2 exactly. For C/E u0 determined as above, each listed coefficient nonzero (1+ζ9^u+ζ9^{2u}≠0 for unit, fixed gate Fourier phases nonzero).
Order3 carrier Oh: a=(0,3e,3d), vshort=(J,0,J−d), J=±1, e,d∈F3; Ov: a=(3e,3e,3d), vshort=(0,J,J−d). Counts18 each. Derive J=a3/3+v3 by b3=y3+r; carrier y3+y1 or y3+y2 forces v1=J or v2=J. Low gate normal B or D, complementary two residues gives sum of two cube roots neverzero. J0 baseline averaged over y1/y2 has constant high mass9 on all gate addresses, cancels except DC; within each r-block baseline has a1=0 since all low residues covered. Thus support199. Full exact DFT base+both unit generators confirms all39,366 coefficient ratios and no support mismatch. Actual phases:
α_E=a3+3v3=u0 on E primitive, zero elsewhere.
α_D=a1 on D and Ov, zero elsewhere.
Block shifts multiply each listed support coefficient by ζ9^{u α_E+v α_D}; baseline order3 r-block contributions have a1=0, unchanged. Hence all81 exact phases analytically.

## 3. Hand P4 of both and P5 of α_D
For any actual word, let nλ be signed primitive coefficient sum mod3 (u0), and J_h,J_v carrier J sums. Physical equality:
n_C=−n_E, n_A=−n_D−n_E, n_B=−n_D+n_E.
Short: n_E+J_h=0,n_D+J_v=0. Exact long/short J equation: sum(a3+3v3)= sum u_C + sum u_E +3(J_h+J_v)=0 mod9, where u_C/u_E actual unit coefficients and others contribute0 except carrier 3J.
P4: n_E≠0 requires E,C plus at least two of A/B/D (p=A−B not any single A/B/D), ≥4 primitives plus Oh to cancel short, impossible. n_D≠0 then A/B/D≥3 plus Ov, no C/E (net0 requires≥2), J equation forces J_h+J_v=0 but J_h=0,J_v≠0. So all tag nets0. For α_E, if E terms present, either C absent (J equation gives sum u_E=0), or C present≥2, E≥2, no others, a2 on E alone gives sum u_E=0. For α_D, if D absent, Ov terms either none or ≥2 (J_v=0), remaining ≤2 primitive of one tag or only carriers; if primitive A/C then their a2=0, B has a1=0, E has a2=2 sum u_E=0 by J equation; if no primitive, O_h a1=0. Thus Ov a1 sum0. If D present and Ov present, each≥2, no other, a1 equality gives α_D=0. If only D plus carriers Oh, Oh a1=0 so done. If D plus other primitive pair, no carrier; A/C a2=0,B a1=0,E a2=2 sum u_E=0 by J equation. Hence D a1 sum0. This covers repeated primitive same-sign triples with net0.
P5 α_D: if n_D≠0 and n_E≠0, E,C≥2 primitive total, need at least two U tags to represent p, hence≥4 primitive plus both carrier types to fix two nonzero shorts, impossible. If n_D≠0 and n_E=0, A/B/D≥3 plus Ov; C/E each net0 needs≥2 so absent, J equation contradicts J_v nonzero, J_h=0. Thus n_D=0. If D present and Ov present each≥2, remaining ≤1 cannot be other primitive (net physical) or Oh (J_h=0), so total a1 α_D=0. If D present and Ov absent, possible Oh only if n_E≠0 or ≥2 Oh. n_E≠0 entails C,E,A,B≥4 primitive in addition to ≥2 D, impossible. If Oh≥2, remaining ≤3 primitives all D, a1 equality. Without carriers short forces all tag nets0, at most two primitive tags, same coordinate argument as P4. If D absent, Ov present≥2; n_E≠0 entails at least E,C,A,B four primitives, impossible. Oh if present≥2, leaving≤1 primitive (can't physical cancel), then a1 equality. If only Ov plus ≤3 primitive, all primitive of one tag with net0; A/C a2=0,B a1=0,E a2=2 sum u_E=0 by J equation. Again a1 sum Ov=0. If both D and Ov absent α_D trivial. Therefore UNIT α_D annihilates all words≤5.
Independent exact actual pair/triple collisions: 4=15,577 all pass both; 5=492,520, α_E fails32,076 (all unit mod3), α_D fails0. 6=1,316,629.

## 4. Explicit independent failures
E five-word: left A(1,0,0;0,0,0)+2B freq(0,2,0;0,0,0)+C(0,0,1;0,0,0), right E(1,8,4;1,0,0)+Oh(0,3,6;2,0,0); α_E diff −4 mod9 nonzero unit, α_D0. Coeff vectors left [729,0,0,0,0,0],[729,0,0,0,0,0],[243,243,243,0,0,0]; right [0,-243,243,243,-243,0],[729,0,0,729,0,0].
D six-word: left B(0,1,0;0,0,0)+C(0,0,1;0,0,0)+C(0,0,5;0,0,0), right −A(8,0,0;0,0,0)+D(1,1,0;0,1,0)+Ov(0,0,6;0,2,0). Unit α_D diff−1; α_E0. Coeff left [729,0,0,0,0,0],[243,243,243,0,0,0],[243,243,0,0,0,243]; right [729,0,0,0,0,0],[729,0,0,0,0,0],[0,0,0,1458,0,0].
Thus α_E,α_D order9 classes independent modulo translations (any nonzero coefficients distinguished by these witnesses); all81 pairwise nontranslation same4. All9 D shifts same5, every distinct pair fails6 (unit defect in W6). Not H5=3H4.

## 5. Exact H4/H5/H6
Support generates G: primitive physical A/B/C span3; at fixed long a, varying correlated d via unit change C or via actual order3 J yields enough short axes; explicit spans mod3: A/B/C physical with vshort0, D gives short e2 after subtract physical, E gives short e1, Oh with a3/3=0 gives v3=1, subtract short e1. Thus translation size3^9.
Exact full Z9 phase kernel direct cyclic decomposition: initial 27 order9 primitive orbit generators and 18 order3 carrier orbit generators. P4 has 5 order9+3 order3 (exp13), P5 4 order9+3 order3 (exp11), P6 3 order9+3 order3 (exp9). Quotient sizes81,9,1. Since α_E/α_D independent order9 and α_D in P5 exact order9, H4=C9²,H5=C9,H6=0. 
Elimination method impose each zero-word linear constraint directly on independent cyclic kernel generators. If a generator has unit evaluation, use it to cancel evaluations on others, drop it (order3 generators adjusted by divisible3 coefficient). If all evaluations divisible3 and some order3 generator nonzero, use it similarly mod3, drop it. Otherwise use one order9 generator evaluated nonzero divisible3, cancel others, retain triple of pivot as order3. Preserves independent product basis, complete kernel. Pair and triple representative comparisons cover all ≤4/5/6 using DC padding.

## 6. Exact full FFT replay (base+unit generators)
```js
const m=(x,n)=>((x%n)+n)%n,B=[9,9,9,3,3,3],st=[1,9,81,729,2187,6561],N=19683,L=[[1,0,0],[0,1,0],[1,1,0],[0,0,1],[1,2,1]],Q=[[0,0],[0,0],[0,1],[0,0],[1,0]],C=[[1,0],[1,0],[0,1]],dot=(a,b)=>a.reduce((s,x,j)=>s+x*b[j],0);
function typ(x){let [x1,x2,x3,y1,y2,y3]=x,r=m(x3-y3,3);return r===0?[0,3,4][x1%3]:r===1?[1,5,6][x2%3]:[2,7,7][m(x1+x2,3)]}
function f(x){let i=typ(x),y=x.slice(3);return i<5?+(m((m(dot(L[i],x.slice(0,3)),9)/3|0)+dot(Q[i],y.slice(0,2)),3)===0):+(m(y[2]+dot(C[i-5],y.slice(0,2)),3)===0)}
function F(x,u=0,v=0){let r=m(x[2]-x[5],3);if(r===2){let z=[...x];z[0]=m(z[0]-v,9);return f(z)}if(typ(x)===4){let z=[...x];z[2]=m(z[2]-u,9);z[5]=m(z[5]-u,3);return f(z)}return f(x)}
function fft(F){let a=new Int32Array(N*6),mass=0;for(let i=0;i<N;i++){let x=B.map((b,j)=>(i/st[j]|0)%b);mass+=a[i*6]=F(x)}for(let ax=0;ax<6;ax++){let d=B[ax],h=st[ax],R=new Int32Array(N*6);for(let start=0;start<N;start+=d*h)for(let j=0;j<h;j++)for(let k=0;k<d;k++)for(let t=0;t<d;t++){let e=9/d*k*t%9;for(let r=0;r<6;r++){let x=a[(start+j+t*h)*6+r],q=(r+e)%9,p=(start+j+k*h)*6;if(q<6)R[p+q]+=x;else{R[p+q-6]-=x;R[p+q-3]-=x}}}a=R}return {a,mass}}
function shift(a,e){let b=Array(6).fill(0);for(let j=0;j<6;j++){let q=m(j+e,9);if(q<6)b[q]+=a[j];else{b[q-6]-=a[j];b[q-3]-=a[j]}}return b}
let R=fft(f),U=fft(x=>F(x,1,0)),V=fft(x=>F(x,0,1)),S=[];
for(let i=0;i<N;i++){let a=Array.from(R.a.slice(i*6,i*6+6)),u=Array.from(U.a.slice(i*6,i*6+6)),v=Array.from(V.a.slice(i*6,i*6+6)),x=B.map((b,j)=>(i/st[j]|0)%b),λ=x.slice(0,3).map(x=>x%3),id=L.findIndex(l=>[1,2].some(k=>l.every((z,j)=>m(k*z,3)===λ[j]))),ph=[id===4?m(x[2]+3*x[5],9):0,id===2?x[0]:0];if(id<0&&C[2].every((c,j)=>x[3+j]===m(c*(x[5]+x[2]/3),3))&&m(x[5]+x[2]/3,3)!==0)ph[1]=x[0];
if(String(u)!==String(shift(a,ph[0]))||String(v)!==String(shift(a,ph[1])))throw Error('phase');if(a.some(Boolean))S.push({x,a,ph})}
let P=new Map,T=new Map,ct4=0,ct5=0,ct6=0,bad5=[0,0],badq5=[0,0],w5=[null,null],w6=[null,null];for(let i=0;i<S.length;i++)for(let j=i;j<S.length;j++){let a=S[i],b=S[j],h=a.x.map((v,k)=>m(v+b.x[k],B[k])).join(),p=P.get(h);if(p){ct4++;for(let t=0;t<2;t++)if(m(a.ph[t]+b.ph[t]-p[0].ph[t]-p[1].ph[t],9))throw Error('4')}else P.set(h,[a,b])}
for(let i=0;i<S.length;i++)for(let j=i;j<S.length;j++)for(let k=j;k<S.length;k++){let a=S[i],b=S[j],c=S[k],h=a.x.map((v,z)=>m(v+b.x[z]+c.x[z],B[z])).join(),p=P.get(h),t0=T.get(h);if(p){ct5++;for(let t=0;t<2;t++){let d=m(a.ph[t]+b.ph[t]+c.ph[t]-p[0].ph[t]-p[1].ph[t],9);if(d){bad5[t]++;w5[t]??=[a,b,c,...p]}if(d%3)badq5[t]++}}if(t0){ct6++;for(let t=0;t<2;t++)if(!w6[t]&&m(a.ph[t]+b.ph[t]+c.ph[t]-t0[0].ph[t]-t0[1].ph[t]-t0[2].ph[t],3))w6[t]=[a,b,c,...t0]}else T.set(h,[a,b,c])}
console.log({mass:[R.mass,U.mass,V.mass],S:S.length,ct4,ct5,bad5,badq5,w5,ct6,w6})
```
Expected mass6561 each,S199, ct4 15577,ct5 492520,bad5/badq5 [32076,0],ct6 1316629.

## 7. Exact mod9 decomposition replay
```js
const m=(x,n)=>((x%n)+n)%n,B=[9,9,9,3,3,3],st=[1,9,81,729,2187,6561],N=19683,L=[[1,0,0],[0,1,0],[1,1,0],[0,0,1],[1,2,1]],Q=[[0,0],[0,0],[0,1],[0,0],[1,0]],key=x=>x.reduce((s,x,j)=>s+x*st[j],0),scale=(x,u)=>x.map((x,j)=>m(x*u,B[j]));let M=new Map,ins=x=>M.set(key(x),x);
ins([0,0,0,0,0,0]);for(let i=0;i<5;i++)for(let u of [1,2,4,5,7,8])for(let d=0;d<3;d++)for(let e=0;e<3;e++){let p=i<3?L[i]:[1,0,0],a=L[i].map((x,j)=>m(u*x+3*d*(j===2?1:0)+3*e*p[j],9));ins([...a,...Q[i].map(x=>m(u*x,3)),m(-d,3)])}
for(let i=0;i<2;i++)for(let d=0;d<3;d++)for(let e=0;e<3;e++)for(let u of [1,2])ins([i?3*e:0,3*e,3*d,i?0:u,i?u:0,m(u-d,3)]);
let S=[...M.values()].sort((a,b)=>key(a)-key(b));M=new Map(S.map((s,i)=>[key(s),i]));let K=[],seen=new Set;for(let i=1;i<S.length;i++)if(!seen.has(i)){let s=S[i],order=s.slice(0,3).some(x=>x%3)?9:3,v=new Uint8Array(S.length);for(let u of [1,2,4,5,7,8]){let j=M.get(key(scale(s,u)));if(j===undefined)throw Error('orbit');seen.add(j);v[j]=m(u*(order===9?1:3),9)}K.push({v,order})}
let checked=0;const inv=d=>[1,2,4,5,7,8].find(x=>m(d*x,9)===1);
function impose(ids,split){checked++;let val=K.map(({v})=>m(ids.reduce((s,i,j)=>s+(j<split?1:-1)*v[i],0),9)),p=val.findIndex(x=>x%3),kind=0;if(p<0){p=val.findIndex((x,j)=>x&&K[j].order===3);kind=1;if(p<0){p=val.findIndex(Boolean);kind=2}}if(p<0)return;let w=K[p].v;for(let j=0;j<K.length;j++)if(j!==p&&val[j]){let d=kind===0?m(val[j]*inv(val[p]),9):m((val[j]/3)*(val[p]/3),3);K[j].v=K[j].v.map((x,i)=>m(x-d*w[i],9))}if(kind===2)K[p]={v:w.map(x=>m(3*x,9)),order:3};else K.splice(p,1)}
function add(a,b){return a.map((x,j)=>m(x+b[j],B[j]))}function stat(){return {o9:K.filter(x=>x.order===9).length,o3:K.filter(x=>x.order===3).length,exp:K.reduce((s,x)=>s+(x.order===9?2:1),0)}}
let init=stat(),P=new Map,T=new Map,ct4=0,ct5=0,ct6=0,coords=Array.from({length:N},(_,i)=>B.map((n,j)=>(i/st[j]|0)%n)),pairs=[];
for(let i=0;i<S.length;i++)for(let j=i;j<S.length;j++){let k=key(add(S[i],S[j]));pairs.push([i,j,k]);if(P.has(k)){ct4++;impose([i,j,...P.get(k)],2)}else P.set(k,[i,j])}let d4=stat();
for(let [i,j,k] of pairs)for(let z=j;z<S.length;z++){let h=key(add(coords[k],S[z]));if(P.has(h)){ct5++;impose([i,j,z,...P.get(h)],3)}}let d5=stat();
for(let [i,j,k] of pairs)for(let z=j;z<S.length;z++){let h=key(add(coords[k],S[z]));if(T.has(h)){ct6++;impose([i,j,z,...T.get(h)],3)}else T.set(h,[i,j,z])}let d6=stat();console.log({S:S.length,init,ct4,ct5,ct6,d4,d5,d6,checked})
```
Expected {S:199,init:{o9:27,o3:18,exp:72},ct4:15577,ct5:492520,ct6:1316629,d4:{o9:5,o3:3,exp:13},d5:{o9:4,o3:3,exp:11},d6:{o9:3,o3:3,exp:9},checked:1824726}. 

## 8. Negative controls / next barrier
Original carrier c0=(0,0), c1=(1,0), c2=(2,1) in thin gate allowed α_E 4-word failure: (0,6,3;0,0,0)+(1,2,1;1,0,0)=DC+(1,8,4;1,0,0), α_E diff−3. Translating all c profiles by (0,2), giving (0,2),(1,2),(2,0), makes both unit P4 pass (18,268 collisions) but both cubes fail5 via rank3 four-circuit + one carrier, because primitive short v3 varies with gate d. Correct current merged horizontal/vertical carrier isolates one direction, gives unit α_D retained5 but E killed. To get both cubes retained need tag-dependent gate variations such that single-carrier rank3 four-circuit repairs blocked, while preserving thin fixed-short long difference support. A common free short direction guard alone not enough. Historical priority remains unconfirmed.

## Root independent audit
Independent 9-residue exact integer Fourier transform pulled actual Boolean base and both unit shifts, then reduced ζ9 coefficients by x^6+x^3+1. Actual three masses 6561, support199, phase recovered by all rotations independently. Packed-coordinate pair/triple sums: 15577,492520,1316629 comparisons, 4th failures0, E fifth failures32076 all unit, D fifth0, D sixth every nonzero residue attained. Independently built phase relation rows on 45 Galois orbits over Z9 and used unit RREF plus divisible-3 residual GF3 row basis, not cyclic kernel update. Initial orders27+18, P4 unit rank37/3-rank3 gives C9^5×C3^3, P5 rank38/3 gives C9^4×C3³, P6 rank39/3 gives C9³×C3³. 1,824,744 total equations including 18 initial 3-order constraints, direct relation count1,824,726. Translation order3^9, independent unit shifts have the asserted exact deck separation. H4=C9²,H5=C9,H6=0. No two proper chains or historical priority claim.
