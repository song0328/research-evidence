# Root independent audit — actual two independent C3 five-deck classes

Original group G=(Z/9)^3×F3^3. Independently recreated nine Boolean functions from formula and executed an alternate integer DFT using all nine cyclotomic exponents and reduction via X^6+X^3+1=0. All 177,147 coefficients exact, support217, each mass6561. Independent pair/triple relation enumeration using vector q: counts at 4/5/6 {"S":217,"ncheck":177147,"masses":[6561,6561,6561,6561,6561,6561,6561,6561,6561],"c4":21466,"c5":665245,"c6":1716418,"defects":["1,0","0,2","2,0","0,1","2,1","2,2","1,1","1,2"]}. Through fifth order no q defects; six-word differences realize all eight nonzero q directions. Consequently all nine actual Boolean sets agree in the 5-deck, are pairwise nontranslations, and differ in the 6-deck. The independent root reran exact kernel verifier giving {"S":217,"vars":54,"ct4":21466,"ct5":665245,"ct6":1716418,"d4":8,"d5":8,"d6":6,"H":[2,2,0],"checked":2403129}. The full phase quotient at 4 and 5 is C3², at 6 trivial, as explained by the C full-support lift obstruction and exact kernel dimensions. Not a two independent order-nine chain and not the original global target; old actual single proper C9→C3→0 preserved. Historical priority unconfirmed; previous Pebody reconstruction work compared separately and additional novelty review before public release. Scope restricted to this actual family.

## Exact construction, proof, and replay
# Two actual independent C3 five-deck classes, exact H4=H5=C3² and H6=0 on original19683
Original G=(Z/9)^3×F3³, pinned original phase source previous notes. NEW actual two order3 chains retained through fifth deck and killed at sixth. NOT two C9→C3 proper chains: exact support has no C9 H4 component, hand obstruction below. Previous actual single C9→C3→0 retained separately. No overall original target claim, no external/public write.

## 1. Boolean construction
Write x=b+3z (b,z∈F3³ standard reps), y∈F3³. Gate index b1+3b2, assignment [A,B,D,C,E,O0,O1,O2,A]. Primitive labels A=e1,B=e2,D=e1+e2,C=e3,E=e1−e2+e3. q_A=q_B=q_C=(0,0), q_D=(0,1), q_E=(1,0). Carrier profile c0=(0,0),c1=(1,0),c2=(2,1). For t=(u,v)∈F3²:
- Primitive cell λ: f_t=1 iff λ·z+qλ·(y1,y2)−qλ·t=0.
- O_i cell: f_t=1 iff y3+c_i·(y1,y2)=0, independent z,t.
Each primitive high fibre mass9. Each O cell averaged over y3 high mass9 (0 or27). Thus all9 Boolean masks mass6561. Actual phases ω^{q(s)·t} in positive Fourier sign convention.

## 2. Exact actual support S217
For primitive Fourier frequency s=(a,v), physical a mod3=uλ, u=1,2, v=(u qλ,0). Long a1,a2 any lifts of physical coords; a3=0 for A/B/D, any unit lift for C/E. Tag counts A18,B18,D18,C54,E54. Every such actual coefficient nonzero: high z Fourier yields nonzero at physical uλ, y1,y2 sums force listed short; y3 free. Low b1,b2 fixed in one gate cell except A two gate cells. For A factors from two gate cells are ζ9^{a·b} values and their ratio is a ninth root (not −1), so no cancellation. Low b3 sum is3 if a3=0, zero if nonzero multiple3, nonzero if a3 unit (3-term geometric sum). Actual order3 frequencies apart DC: a=(3d1,3d2,0), v=(u c_i,u), d1,d2∈F3,u=1,2, i=0,1,2. Each18, no other contributions. For v3=0 high fibres averaged over y3 have constant mass9 independent low b,y1,y2, so DC only among order3. For v3≠0 each listed carrier has exactly one gate contribution, nonzero; primitive sectors independent y3. S size217. Full primitive/short residue span6: A/B/C long basis; O0 provides y3, O1−O0 and O2−2O1 plus appropriate O0 yield y1,y2. Hence S generates G, translation phase group size3^9.
All9 full FFT exact coefficient checks 177,147 PASS, support217 and masses6561. Primitive multipliers ω^{u qλ·t}, order3 unchanged.

## 3. All9 equal5 deck (hand proof)
For actual ≤5 zero-sum word, net phase vector q equals sum of primitive short first two coords. If no carrier, q=0 by short equality. Nonzero carrier count cannot be1 (v3 carrier ±1, primitive v3=0). If ≥2 carriers then ≤3 primitive terms. A net physical zero among ≤2 primitives is either none or opposing same label, q0. Three primitive terms either all same projective label (net coeff0) or distinct collinear projective tags. The five physical tags have exactly one distinct triangle A,B,D: C and E span plane meeting AB plane in missing p=A−B, so no cross triangle. Thus only possible nonzero q defect is ±q_D=(0,±1) in the vertical short projective direction. For three primitives and two carriers (length5), carrier v3 must be opposite, short first two sum c_i−c_j up to sign. These differences are zero or one of nonvertical directions (1,0),(2,1),(1,1), never vertical. Can't cancel q defect. DC merely pads. So q annihilates every ≤5 actual relation. All Fourier phase products equal through 5, hence actual equal decks (standard Fourier deck identity). This is not just matching moments or same two-point marginals.

## 4. Actual six relations witness both independent nontranslations
W1 all six signed frequencies sum0 in G:
(4,8,4;1,0,0),(0,0,5;0,0,0),(5,0,0;0,0,0),(0,1,0;0,0,0),(0,0,0;0,0,1),(0,0,0;2,0,2).
Their respective coeffs in ζ9^0..ζ9^5 basis [0,-243,243,243,-243,0], [243,243,0,0,0,243], [729,729,0,0,0,0], [729,0,0,0,0,0], [729,0,0,0,0,0], [729,0,0,0,0,0]. q sum=(1,0).
W2:
(7,0,0;0,0,0),(0,7,0;0,0,0),(2,2,0;0,2,0),(0,0,0;0,0,1),(0,0,0;1,0,1),(0,0,0;2,1,1).
Coeffs [729,0,0,0,0,729], [729,0,0,0,0,0], [0,0,0,0,729,0], last three [729,0,0,0,0,0]. q sum=(0,2).
Thus every nonzero difference t of nine parameters fails at least one six-word phase identity, so every pair nontranslation (translations annihilate all zero words) and sixth decks distinct. This establishes actual nine nontranslation classes in same5 family.

## 5. Exact H4=H5=C3²,H6=0; no C9 in this model
Any R-valued P4 phase α (unit equivariance follows Galois or repeated 3-word relation) has differences on actual same-short C tag full 3R³. For fixed orientation C and short0, support includes ALL high-long lifts. H4 pair equality gives shared δ(h) on h∈3R³ independent basepoints, and additivity by chaining three C points. If s primitive any tag, 4s−s=3s=3λ at fixed short, so 3α(s)=δ(3λ), actual q residue physical-linear. Subtract long translation phase to make all α values divisible3 (order3 frequencies already divisible3). Hence P4/P5/P6 quotients exponent3, all captured by F3-valued β where α=3β. Translation phase subgroup inside such β has dim6, since |G|=3^9 and primitive residues span3; translation long component must divisible3 (3 coordinates), short arbitrary (3). 
Exact kernel dimensions β P4=8,P5=8,P6=6 on 54 unit-orbit variables. Therefore H4=H5=C3²,H6=0 exactly (not just subgroup). This also proves no nonzero q phase from our two families lifts to an order9 P4 phase (q_A=q_B=q_C=0, δ all zero but D/E nonzero). Independent inhomogeneous lift elimination on all 21,466 pair collisions found inconsistency for four projective nonzero combinations (1,0),(0,1),(1,1),(1,2), as predicted. Thus genuine new order3 fifth-deck retention; not original target C9²→C3²→0. To get C9 need thin long support without full fixed-short C, while retaining two-carrier short-direction avoidance.

## 6. Replay exact Fourier and witnesses
Standalone JS, run as Node or V8:
```js
const m=(x,n)=>((x%n)+n)%n,base=[9,9,9,3,3,3],st=[1,9,81,729,2187,6561],N=19683,L=[[1,0,0],[0,1,0],[1,1,0],[0,0,1],[1,2,1]],Q=[[0,0],[0,0],[0,1],[0,0],[1,0]],C=[[0,0],[1,0],[2,1]],gate=[0,1,2,3,4,5,6,7,0],dot=(a,b)=>a.reduce((s,x,j)=>s+x*b[j],0);
function f(x,u=0,v=0){let b=x.slice(0,3).map(x=>x%3),z=x.slice(0,3).map(x=>x/3|0),y=x.slice(3),i=gate[b[0]+3*b[1]];if(i<5)return m(dot(L[i],z)+dot(Q[i],y.slice(0,2))-Q[i][0]*u-Q[i][1]*v,3)===0?1:0;return m(y[2]+dot(C[i-5],y.slice(0,2)),3)===0?1:0}
function fft(F){let arr=new Int32Array(N*6),mass=0;for(let i=0;i<N;i++){let x=base.map((b,j)=>(i/st[j]|0)%b);mass+=arr[i*6]=F(x)}for(let ax=0;ax<6;ax++){let d=base[ax],h=st[ax],R=new Int32Array(N*6);for(let start=0;start<N;start+=d*h)for(let j=0;j<h;j++)for(let k=0;k<d;k++)for(let t=0;t<d;t++){let e=9/d*k*t%9;for(let r=0;r<6;r++){let x=arr[(start+j+t*h)*6+r],q=(r+e)%9,idx=(start+j+k*h)*6;if(q<6)R[idx+q]+=x;else{R[idx+q-6]-=x;R[idx+q-3]-=x}}}arr=R}return {arr,mass}}
function shift(a,e){let R=Array(6).fill(0);for(let j=0;j<6;j++){let q=m(j+e,9);if(q<6)R[q]+=a[j];else{R[q-6]-=a[j];R[q-3]-=a[j]}}return R}
let R=fft(f),S=[],M=new Map,counts={};for(let i=0;i<N;i++){let a=Array.from(R.arr.slice(i*6,i*6+6));if(!a.some(Boolean))continue;let x=base.map((b,j)=>(i/st[j]|0)%b),λ=x.slice(0,3).map(x=>x%3),q=[0,0],typ='DC';if(λ.some(Boolean)){let found=false;for(let j=0;j<5;j++)for(let u of [1,2])if(λ.every((x,k)=>x===m(u*L[j][k],3))){q=Q[j].map(x=>m(u*x,3));typ='P'+j;found=true;if(x[3]!==q[0]||x[4]!==q[1]||x[5]!==0)throw Error('bad primitive')}if(!found)throw Error('tag')}else if(x.some(Boolean)){let u=x[5];if(!u||!C.some(c=>c.every((v,j)=>m(u*v,3)===x[3+j])))throw Error('bad carrier');typ='O'+C.findIndex(c=>c.every((v,j)=>m(u*v,3)===x[3+j]))}counts[typ]=(counts[typ]||0)+1;S.push({x,q,a,typ});M.set(x.join(),S.at(-1))}
let checks=0;for(let u=0;u<3;u++)for(let v=0;v<3;v++){let T=fft(x=>f(x,u,v));if(T.mass!==R.mass)throw Error('mass');for(let i=0;i<N;i++){let x=base.map((b,j)=>(i/st[j]|0)%b),s=M.get(x.join()),q=s?.q||[0,0],a=Array.from(R.arr.slice(i*6,i*6+6));if(String(Array.from(T.arr.slice(i*6,i*6+6)))!==String(shift(a,3*(q[0]*u+q[1]*v))))throw Error('ratio');checks++}}
const W1=[[4,8,4,1,0,0],[0,0,5,0,0,0],[5,0,0,0,0,0],[0,1,0,0,0,0],[0,0,0,0,0,1],[0,0,0,2,0,2]],W2=[[7,0,0,0,0,0],[0,7,0,0,0,0],[2,2,0,0,2,0],[0,0,0,0,0,1],[0,0,0,1,0,1],[0,0,0,2,1,1]];
for(let W of [W1,W2]){if(!base.every((n,j)=>m(W.reduce((s,x)=>s+x[j],0),n)===0))throw Error('sum');let Z=W.map(x=>M.get(x.join()));if(Z.some(x=>!x))throw Error('missing');console.log(Z)}
console.log({mass:R.mass,S:S.length,counts,checks})
```
Expected S217 counts DC1,P0/P1/P2 18 each,P3/P4 54 each,O0/O1/O2 18 each; checks177147.

## 7. Exact phase kernel replay (support generation independent of FFT)
```js
const m=(x,n)=>((x%n)+n)%n,L=[[1,0,0],[0,1,0],[1,1,0],[0,0,1],[1,2,1]],Q=[[0,0],[0,0],[0,1],[0,0],[1,0]],C=[[0,0],[1,0],[2,1]],B=[9,9,9,3,3,3],st=[1,9,81,729,2187,6561],N=19683,key=x=>x.reduce((s,x,j)=>s+x*st[j],0),scale=(x,u)=>x.map((x,j)=>m(x*u,B[j])),S=[{x:[0,0,0,0,0,0],q:[0,0]}];
for(let i=0;i<5;i++)for(let a=0;a<9;a++)for(let b=0;b<9;b++)for(let c=0;c<9;c++)for(let u of [1,2])if([a,b,c].every((v,j)=>v%3===m(u*L[i][j],3))&&(i>=3||c===0))S.push({x:[a,b,c,...Q[i].map(v=>m(u*v,3)),0],q:Q[i].map(v=>m(u*v,3))});
for(let c of C)for(let a=0;a<9;a+=3)for(let b=0;b<9;b+=3)for(let u of [1,2])S.push({x:[a,b,0,...c.map(v=>m(u*v,3)),u],q:[0,0]});
S.sort((a,b)=>key(a.x)-key(b.x));let M=new Map(S.map((s,i)=>[key(s.x),i])),R=[],V=[];for(let i=1;i<S.length;i++){let s=S[i],orb=[1,2,4,5,7,8].map(u=>[M.get(key(scale(s.x,u))),u]),j=Math.min(...orb.map(x=>x[0]));let r=V.findIndex(x=>x===j);if(r<0){r=V.length;V.push(j)}let u=[1,2,4,5,7,8].find(u=>key(scale(S[j].x,u))===key(s.x));R[i]=[r,u%3]}
let K=Array.from({length:V.length},(_,j)=>Uint8Array.from(S.map((s,i)=>i&&R[i][0]===j?R[i][1]:0))),checked=0;
function impose(ids,split){checked++;let val=K.map(v=>m(ids.reduce((s,i,j)=>s+(j<split?1:-1)*v[i],0),3)),p=val.findIndex(Boolean);if(p<0)return;let w=K[p],inv=val[p];for(let j=0;j<K.length;j++)if(j!==p&&val[j]){let d=m(val[j]*inv,3);K[j]=K[j].map((x,i)=>m(x-d*w[i],3))}K.splice(p,1)}
function add(a,b){return a.map((x,j)=>m(x+b[j],B[j]))}
let P=new Map,T=new Map,ct4=0,ct5=0,ct6=0,coords=Array.from({length:N},(_,i)=>B.map((n,j)=>(i/st[j]|0)%n)),pairs=[];
for(let i=0;i<S.length;i++)for(let j=i;j<S.length;j++){let k=key(add(S[i].x,S[j].x));pairs.push([i,j,k]);if(P.has(k)){ct4++;impose([i,j,...P.get(k)],2)}else P.set(k,[i,j])}let d4=K.length;
for(let [i,j,k] of pairs)for(let z=j;z<S.length;z++){let h=key(add(coords[k],S[z].x));if(P.has(h)){ct5++;impose([i,j,z,...P.get(h)],3)}}
let d5=K.length;
for(let [i,j,k] of pairs)for(let z=j;z<S.length;z++){let h=key(add(coords[k],S[z].x));if(T.has(h)){ct6++;impose([i,j,z,...T.get(h)],3)}else T.set(h,[i,j,z])}
let d6=K.length;console.log({S:S.length,vars:V.length,ct4,ct5,ct6,d4,d5,d6,H:[d4-6,d5-6,d6-6],checked})
```
Output {S:217,vars:54,ct4:21466,ct5:665245,ct6:1716418,d4:8,d5:8,d6:6,H:[2,2,0],checked:2403129}. Pair first-representative compare complete; triple-vs-pair covers ≤5 words with DC padding; triple-vs-triple covers ≤6. Kernel basis update eliminates one independent equation at a time (nonzero pivot val, inverse identical mod3). No floating-point.
