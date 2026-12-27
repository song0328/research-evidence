# Exact quadratic and cubic C1 spline dimensions on interior forests

**Scope:** Polygonal disk conforming triangulations, forest and no-collinearity for both degrees; broader cubic peel only sufficient; nonempty core not counterexample.

**Prior-work review (27 December 2026):** Romero–Bodombo strongly collapsible quadratic theorem, Wu–Deng and Potu cubic universal counterexamples, classical Schumaker smoothing cofactors, Qiu interpolation distinct, prior all credited. Forest dimension and cubic peel scoped sufficient class. Primary source: https://arxiv.org/html/2610.08470v1.

# Cofactor direction peeling for planar C1 cubic splines, and exact quadratic/cubic dimensions on interior forests
Public spline geometry, 2026-12-24. 

Primary framing: Aranzazu Romero and Renaldi-Bradley Bodombo, arXiv:2608.24120v1, https://arxiv.org/html/2608.24120v1 , Theorem 5.7, establishes C1 quadratic Strang dimension on strongly collapsible meshes with noncollinearity condition. X. Wu and J. Deng, arXiv:2609.02424, already refute cubic universal formula. Pratyush Potu, arXiv:2610.08470v1, https://arxiv.org/html/2610.08470v1 , Theorem 3.1, refutes cubic formula even with no collinear incident edges; §5.2 asks for further collapse-type connections. Potu cites G. Jaklič and J. Kozak (2005) positive cubic boundary deletion classes in Thm5.1 and degree-bound Cor5.2. Classical smoothing cofactors and spline homology of Schumaker, Billera, Morgan–Scott are foundational; our specific direction peel is a new derivation using this framework, not a claim of inventing cofactor analysis. Junkai Qiu, arXiv:2609.06364v1, https://arxiv.org/html/2609.06364v1 , refutes vertex interpolation even on an interior tree, but his example attains dimension lower bound; interpolation is distinct from dimension. Targeted searches of Zenodo, aiXiv/aixiv.org, ai.viXra.org, and TrureTuring with Strang/spline dimension/class terms returned no matching exact criterion. No priority assertion. The universal conjectures are already resolved negatively; the open classification of geometry/topology classes and explicit Potu §5 connection is the precise target.

Setting: a finite nondegenerate conforming straight-line triangulation of a polygonal disk. E_i=# interior edges (shared by two triangles, including edges with boundary endpoint), I=# interior vertices, F=# triangles. Let σ=# singular interior vertices whose incident edge directions lie on exactly two lines (necessarily four incident edges, since no overlapping rays are possible and full turn requires ≥3 angles). Let S_d^1 be continuous differentiable piecewise polynomials total degree≤d, no boundary restrictions. For d=2,3 Schumaker lower is LB_d=binom(d+2,2)F−(2d+1)E_i+3I+σ.

Theorem A. For every such triangulation with a forest induced by its interior vertices and no distinct incident edges collinear at any interior vertex, dim S_d^1=LB_d for d=2 and d=3. Equivalently one may assume every triangular FACE has a boundary vertex (this forces interior-induced forest in a disk: any interior simple polygonal cycle encloses a triangulated region of the disk containing no boundary vertex, because the disk exterior together with its boundary is connected and cannot cross the interior cycle; enclosed triangular faces are all interior). Do not claim triangle-free interior graphs can be cyclic in a disk. This theorem allows arbitrary vertex degrees, unlike cited older max-degree sufficient condition, and includes meshes with no boundary vertex meeting only two or four triangles, so prior collapse algorithms cannot start. There is no claim vertex interpolation is surjective.

Theorem B (two-level direction peel for cubics, even with collinearities). At an interior vertex v group incident edges by their *unoriented supporting line direction*, not by individual edges. Maintain sets B-zero and inactive, initially empty. Treat each direction with any boundary neighbor or inactive interior neighbor as strong (weight2); each other direction with any B-zero interior neighbor is weak (weight1); directions without either weigh0. If sum≥4, mark v B-zero. For any B-zero v, consider directions having boundary or B-zero neighbor. If there are at least min(3,total distinct incident directions), mark v inactive. Repeat until no changes. If all interior vertices inactive, then dim S_3^1=LB_3. If not, the nonempty core is merely an unresolved residue, not a counterexample. More strongly, cubic defect can only arise from remaining active local dual variables, with the singular trivial annihilator removed. Each mark is a certificate valid for any homogeneous row dependence. In particular any interior vertex with two distinct directions to boundary neighbors is immediately B-zero; if all are so, all inactive in next step. This handles an actual triangle of interior vertices in example below and singular vertices via inactive stronger step. In no-collinearity case, a nonempty terminal core must contain an all-core triangular face: if none, every v in core has at least two neighbors outside core (consecutive core neighbors would give such triangular face), yielding two distinct strong directions from boundary or inactive vertices, hence B-zero; then all core vertices B-zero and hence inactive, contradiction. This is a necessary structural restriction for any dimension defect, not just no-chord/reduction rules.

Proof of cofactor representation. Across each interior edge e, two degree-d polynomial pieces agree in value and first derivatives iff their difference is divisible by ℓ_e², where affine linear ℓ_e=0 is the line containing e. This follows by affine coordinates on e: if polynomial vanishes along t=0, coefficient of t^0 is zero, and gradient vanishing forces coefficient t^1 zero. Thus difference has form ℓ_e² q_e with q_e constant for d=2 and affine for d=3. Orient dual edges between adjacent triangles; fixed sign convention per edge. The connected planar dual graph over triangles has E_i edges and F vertices; bounded complementary faces correspond exactly to interior vertices, since the primal domain is a disk. Its cycle space has basis boundaries of these bounded faces (Euler E_i−F+1=I, independence by face-boundary basis of a connected planar graph). Therefore local signed sum of ℓ_e² q_e around every interior vertex v is necessary and sufficient for global integration of differences: choose polynomial on one triangle and integrate along paths; fundamental cycles sum zero so path-independent. Each local polynomial identity has homogeneous components centered at v of degree2 (three coefficients) and additionally degree3 (four coefficients) for cubic. The dimension equals 6+E_i−rank C_2 for quadratic, 10+3E_i−rank C_3 for cubic. Euler identities convert full local rank 3I−σ or 7I−σ respectively to LB_d. Across a shared interior-interior edge the signed cycle coefficients at its two endpoints are opposite; sign choices do not alter following zero arguments. Boundary-endpoint interior edge belongs only to interior vertex cycle.

Dual formulation: Let A_v be linear functional on homogeneous quadratics in local (X,Y), B_v on homogeneous cubics (only d=3). A dependence of rows of C_3 requires that the signed sum of evaluations of edge column q_e be zero for every affine q_e. At v, this evaluation is
A_v(l_e²)q_e(v)+ B_v(l_e²∇q_e·(X,Y)),
where l_e is the homogeneous part of ℓ_e in coordinates centered at v. For C_2 only A_v(l_e²)q_e with q_e constant. In cubic case:
(i) for boundary neighbor or inactive interior neighbor (zero edge contribution for every q_e), q_e(v) and its two gradient coefficients may vary independently, forcing A_v(l_e²)=0 and B_v(l_e² L)=0 for every homogeneous linear L;
(ii) for neighbor with B=0, choose q_e=ℓ_e to force B_v(l_e³)=0 (zero values at both endpoints); and if B_v=0 as well, q_e(v),q_e(u) vary independently, forcing both A_v(l_e²)=0,A_u(l_e²)=0. Independent endpoint values hold because endpoints distinct.
Define homogeneous cubic f(a,b)=B_v((a X+b Y)^3) in dual direction variables. Condition B_v(l_e³)=0 means projective root at coefficient direction (a,b); condition B_v(l_e² L)=0 for every L means both partial derivatives of f vanish there, hence at least double root (Euler implies f=0 there). A nonzero real homogeneous cubic has at most three projective roots counted with multiplicity, by dehomogenization in a chart or counting root at infinity separately. Thus strong+weak weights≥4 force f identically zero and B_v=0, since coefficient factors 1,3,3,1 invertible. Similarly A_v evaluation on line squares is a binary quadratic in dual direction; three distinct roots forces zero, and with only two possible incident directions vanishing on those already implies zero contribution on every incident edge. This verifies monotone marks in Theorem B. If all inactive, a row dependence has B_v=0 everywhere and A_v annihilates all incident squares; each nonsingular A_v=0, each singular contributes exactly one independent free local A_v (2 independent line squares). Conversely all such singular dependencies actually occur. Row dependency space dimension σ, desired exact rank. Core statement follows as described.

Theorem A cubic corollary. No interior-only triangular face implies no consecutive interior neighbors around an interior v; otherwise the intervening triangle is all interior. The cyclic link has degree≥3, hence at least two boundary neighbors. Under no-collinear-at-interior hypothesis they have different directions, so every v immediately B-zero. All then inactive, completing cubic case.

Theorem A quadratic proof. At a vertex v boundary-neighbor edges force A_v(l_e²)=0. At least two distinct boundary directions exist as before. If ≥3, A_v=0. If exactly2, any nonzero A_v is a binary quadratic whose projective roots exactly those two directions. Any incident interior edge to a vertex with A=0 thus forces A_v=0 by noncollinearity; this propagates along connected components of the interior-induced graph. Each such component must have some vertex with ≥3 boundary neighbors. Suppose all vertices in it have exactly two. If u,v are adjacent interior vertices, each of their two incident triangles has its third vertex on boundary, distinct third vertices because nondegenerate conforming triangulation. Thus u,v share both boundary neighbors, and by connectivity entire component has the same boundary pair b1,b2. (For a singleton component this pair is also fixed.) Take union of all triangles incident to any vertex of component. Any edge of its oriented boundary cannot have a component interior endpoint, since all triangles incident to that endpoint included and such edges are not domain boundary. It also cannot have another interior endpoint outside component: adjacency would put that endpoint in the component. All boundary endpoints must therefore be in {b1,b2}. Only one possible edge b1b2 exists, which cannot be the nonzero boundary chain of a nonempty planar triangle union. For rigor orient all triangles positively; internal edges cancel, boundary chain has zero 0-boundary, so cannot be a single edge with ±1 coefficient, or zero because sum of signed triangle areas positive (by planar shoelace formula area equals boundary integral). Contradiction. Thus a vertex ≥3 exists; propagate A=0 throughout. Full rank 3I, σ=0 by noncollinearity, giving LB_2.

Controls and scope. Native JS exact integer coordinates and actual mesh incidence, two independent matrices: local cofactor map and direct polynomial piece continuity constraints (evaluate along each edge at d+1 distinct sample points, normal derivatives at d distinct sample points, using rational parameter points, reducing exactly mod 1000003). Modular rank reaches proven upper for all positive examples, certifying actual rational rank. Fraction-free exact integer elimination independently computes cofactor ranks on quadratic cases, singular strip, and actual published cubic Potu counterexample. 
* Seven generated forest meshes with one interior branching center and 0..6 insertions along each of three outer edges; each new vertex is a positive barycentric combination in a real triangle, noncollinearity checked, all triangles nondegenerate. V up to22, I up to19, F up to39. Boundary min degree up to15; all cubic and quadratic formulas hold. For chain2+, min boundary degree≥7, so cited Potu/Jaklic boundary star reductions cannot start, no chords (only boundary triangle), and strong collapse cannot start. Arbitrarily many insertions possible via generic positive rational barycentric coordinates avoiding finitely many prohibited lines.
* Actual interior-triangle mesh V6,I3,F7 reaches cubic dimension16; criterion beyond forests.
* Singular strip P=(-2,0),(2,0),(0,3),(0,-3),(0,0),(0,1),(0,-1) with 8 actual triangles. Cubic weak-only peel leaves v4; full inactive-direction peel clears, exact cofactor rank20 and dim20=LB, σ=1. This is a true positive control for stronger direction transfer, not just counting lines.
* Potu arXiv:2610.08470 Table 1/Remark3.3 and Eq3.1 actual integer transformed 18-vertex,31-triangle mesh pinned in checker. Core all15 interior vertices; exact cofactor rank104<105 and direct continuity rank269 verify dim41 versus40.
* Explicit additional quadratic negative mesh (Morgan–Scott-type, not priority claim): outer vertices (0,0),(12,0),(0,12), inner (2,5),(5,2),(5,5); triangles in second checker; positive oriented all, valid nested-triangle straight-line triangulation with no collinear incident edges, interior cycle. Exact rank8<9, direct rank35 gives dim7 versus6. Contrasts no-collinearity alone with forest condition.

To replay run each source as native JS function body; each ends return with actual output. Quadratic checker embeds common geometry/linear algebra routines for standalone use. The underlying topology proof and criterion sufficient, not complete dimension classification. No runtime performance or priority claim.

## Cubic checker

const assert=(c,m='assert')=>{if(!c)throw Error(m)};
const abs=x=>x<0n?-x:x;
function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a}
function dir(P,u,v){let a=P[v][0]-P[u][0],b=P[v][1]-P[u][1],g=gcd(a,b);assert(g>0n);a/=g;b/=g;if(a<0n||a===0n&&b<0n){a=-a;b=-b;}return a+','+b}
function geometry(P,T){
 const map=new Map(), adj=P.map(()=>new Set());
 for(let [ti,tr] of T.entries()){
  assert(new Set(tr).size===3);let [u,v,w]=tr;
  let area=(P[v][0]-P[u][0])*(P[w][1]-P[u][1])-(P[v][1]-P[u][1])*(P[w][0]-P[u][0]);assert(area!==0n);
  for(let [a,b] of [[u,v],[v,w],[w,u]]){
   adj[a].add(b);adj[b].add(a);
   if(a>b)[a,b]=[b,a];let k=a+','+b;
   if(!map.has(k))map.set(k,{u:a,v:b,ts:[]});map.get(k).ts.push(ti);}
 }
 let edges=[...map.values()],bd=new Set();for(let e of edges){assert(e.ts.length<=2);if(e.ts.length===1){bd.add(e.u);bd.add(e.v);}}
 let I=[...P.keys()].filter(v=>!bd.has(v)),IE=edges.filter(e=>e.ts.length===2);
 assert(P.length-edges.length+T.length===1&&IE.length-T.length+1===I.length);
 return {P,T,adj,bd,I,IE,sigma:I.filter(v=>new Set([...adj[v]].map(u=>dir(P,v,u))).size===2).length};
}
function peel(G,strong=true){
 let B=new Set(),Z=new Set(),rounds=0,change=true;
 while(change){change=false;rounds++;
  for(let v of G.I){
   let d=new Map(),covered=new Set(),all=new Set();
   for(let u of G.adj[v]){
    let k=dir(G.P,v,u);all.add(k);
    let s=G.bd.has(u)||(strong&&Z.has(u));let weak=B.has(u);
    if(s||weak)covered.add(k);
    if(s||weak)d.set(k,Math.max(d.get(k)||0,s?2:1));
   }
   if(!B.has(v)&&[...d.values()].reduce((a,b)=>a+b,0)>=4){B.add(v);change=true;}
   if(B.has(v)&&!Z.has(v)&&covered.size>=Math.min(3,all.size)){Z.add(v);change=true;}
  }
 }
 return {B:[...B].sort((a,b)=>a-b),Z:[...Z].sort((a,b)=>a-b),rounds,core:G.I.filter(v=>!Z.has(v))};
}
const p=1000003;
const md=x=>{x%=p;return x<0?x+p:x};
const M=x=>Number((x%BigInt(p)+BigInt(p))%BigInt(p));
function inv(x){let r=1,k=p-2;while(k){if(k&1)r=md(r*x);x=md(x*x);k>>=1;}return r}
function rankmod(A){A=A.map(r=>r.map(M));let R=0;
 for(let j=0;j<(A[0]?.length||0)&&R<A.length;j++){
  let i=R;while(i<A.length&&!A[i][j])i++;if(i===A.length)continue;
  [A[i],A[R]]=[A[R],A[i]];
  let q=inv(A[R][j]);for(let h=j;h<A[R].length;h++)A[R][h]=md(A[R][h]*q);
  for(let i=R+1;i<A.length;i++)if(A[i][j]){let q=A[i][j];for(let h=j;h<A[i].length;h++)A[i][h]=md(A[i][h]-q*A[R][h]);}R++;
 }return R;
}
function rankexact(A){A=A.map(r=>r.slice());let R=0;
 for(let j=0;j<(A[0]?.length||0)&&R<A.length;j++){
  let i=R;while(i<A.length&&A[i][j]===0n)i++;if(i===A.length)continue;
  [A[i],A[R]]=[A[R],A[i]];
  for(let i=R+1;i<A.length;i++)if(A[i][j]!==0n){
   let a=A[R][j],b=A[i][j],g=gcd(a,b);a/=g;b/=g;
   for(let h=j;h<A[i].length;h++)A[i][h]=a*A[i][h]-b*A[R][h];
   let c=0n;for(let h=j+1;h<A[i].length;h++)c=gcd(c,A[i][h]);
   if(c>1n)for(let h=j+1;h<A[i].length;h++)A[i][h]/=c;
  }R++;
 }return R;
}
function cofactor(G){
 let A=Array.from({length:7*G.I.length},()=>Array(3*G.IE.length).fill(0n));
 let vi=new Map(G.I.map((v,i)=>[v,i]));
 for(let [ei,e] of G.IE.entries()){
  let [u,v]=[e.u,e.v],x=G.P[v][0]-G.P[u][0],y=G.P[v][1]-G.P[u][1],a=y,b=-x;
  let Q=[a*a,2n*a*b,b*b];
  for(let [z,sg] of [[u,1n],[v,-1n]])if(vi.has(z)){
   let vs=G.P[z];
   let coeffs=[[1n,0n,0n],[vs[0],1n,0n],[vs[1],0n,1n]];
   for(let [j,[c,g,h]] of coeffs.entries()){
    let vals=[...Q.map(t=>t*c),Q[0]*g,Q[1]*g+Q[0]*h,Q[2]*g+Q[1]*h,Q[2]*h];
    for(let k=0;k<7;k++)A[7*vi.get(z)+k][3*ei+j]=sg*vals[k];
   }
  }
 }
 return A;
}
// Direct piecewise polynomial continuity matrix, modular only. Multiply each
// row by harmless denominators by sampling edge t=0,1/3,2/3,1,
// with gradient normal at t=0,1/2,1.
function direct(G){
 let A=[],mons=[];for(let d=0;d<=3;d++)for(let i=0;i<=d;i++)mons.push([i,d-i]);
 function power(x,a){let z=1n;for(let i=0;i<a;i++)z=z*x%BigInt(p);return z}
 for(let e of G.IE){
  let X=G.P[e.u].map(x=>BigInt(M(x))),Y=G.P[e.v].map(x=>BigInt(M(x)));
  let nx=Y[1]-X[1],ny=X[0]-Y[0];
  function row(k,d,normal){
   let t=BigInt(md(k*inv(d))),x=(X[0]+t*(Y[0]-X[0]))%BigInt(p),y=(X[1]+t*(Y[1]-X[1]))%BigInt(p);
   let r=Array(10*G.T.length).fill(0n);
   for(let [h,[i,j]] of mons.entries()){
    let q=normal?(i?nx*BigInt(i)*power(x,i-1)*power(y,j):0n)+(j?ny*BigInt(j)*power(x,i)*power(y,j-1):0n):power(x,i)*power(y,j);
    r[10*e.ts[0]+h]=q;r[10*e.ts[1]+h]=-q;
   }A.push(r);
  }
  for(let k=0;k<=3;k++)row(k,3,false);for(let k=0;k<=2;k++)row(k,2,true);
 }
 return A;
}
function noColl(G){return G.adj.every((s,v)=>new Set([...s].map(u=>dir(G.P,v,u))).size===s.size)}
let seed=648241;
function rand(){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return seed>>>0}
function insert(P,T,idx){
 let tri=T[idx];
 for(let trial=0;trial<1000;trial++){
  let w=[1n+BigInt(rand()%13),1n+BigInt(rand()%13),1n+BigInt(rand()%13)],s=w.reduce((a,b)=>a+b),n=P.length;
  let PP=P.map(([x,y])=>[s*x,s*y]);PP.push([0,1].map(h=>w.reduce((z,v,i)=>z+v*P[tri[i]][h],0n)));
  let [a,b,c]=tri,TT=T.filter((_,i)=>i!==idx).concat([[a,b,n],[b,c,n],[c,a,n]]);
  let G=geometry(PP,TT);if(noColl(G))return [PP,TT];
 }
 throw Error('insertion failed')
}
function chains(s){
 let P=[[0n,0n],[12n,0n],[0n,12n]],T=[[0,1,2]];[P,T]=insert(P,T,0);
 for(let [a,b] of [[0,1],[1,2],[0,2]])for(let j=0;j<s;j++){
  let i=T.findIndex(t=>t.includes(a)&&t.includes(b));assert(i>=0);[P,T]=insert(P,T,i);
 }
 return geometry(P,T);
}
function tripleCycle(){
 let P=[[0n,0n],[12n,0n],[0n,12n]],T=[[0,1,2]];
 [P,T]=insert(P,T,0);[P,T]=insert(P,T,T.findIndex(t=>t.includes(0)&&t.includes(1)&&t.includes(3)));
 [P,T]=insert(P,T,T.findIndex(t=>t.includes(1)&&t.includes(3)&&t.includes(4)));
 return geometry(P,T)
}
function verify(G,name,exact=false){
 let P=peel(G),W=peel(G,false),C=cofactor(G),r=rankmod(C),R=exact?rankexact(C):r;
 let dim=10+3*G.IE.length-R,LB=10*G.T.length-7*G.IE.length+3*G.I.length+G.sigma;
 let rd=rankmod(direct(G));assert(10*G.T.length-rd===dim);
 if(!P.core.length)assert(dim===LB);
 return {name,V:G.P.length,I:G.I.length,F:G.T.length,boundaryMinDegree:Math.min(...[...G.bd].map(v=>G.adj[v].size)),sigma:G.sigma,core:P.core,weakCore:W.core,dim,LB,cofactorRank:R,directRank:rd,exact};
}
let out=[];
for(let i=0;i<=6;i++)out.push(verify(chains(i),'chain'+i));
out.push(verify(tripleCycle(),'interior_triangle'));
let P=[[-2,0],[2,0],[0,3],[0,-3],[0,0],[0,1],[0,-1]].map(r=>r.map(BigInt));
let T=[[0,4,5],[4,1,5],[0,5,2],[5,1,2],[0,6,4],[6,1,4],[0,3,6],[3,1,6]];
out.push(verify(geometry(P,T),'singular_strip',true));
P=[[-18,9],[-14,10],[-14,4],[-24,-24],[-24,48],[-8,16],[-12,6],[-8,-8],[4,-14],[9,-18],[48,-24],[9,9],[4,10],[6,6],[16,-8],[6,-12],[10,-14],[10,4]].map(r=>r.map(BigInt));
T=[[0,2,1],[0,3,2],[0,4,3],[0,1,4],[1,5,4],[1,6,5],[1,2,6],[2,7,6],[2,3,7],[3,8,7],[3,9,8],[3,10,9],[4,11,10],[4,12,11],[4,5,12],[5,6,7],[5,13,12],[5,14,13],[5,7,14],[7,15,14],[7,8,15],[8,16,15],[8,9,16],[9,10,16],[10,17,14],[10,14,16],[10,11,17],[11,12,17],[12,13,17],[13,14,17],[14,15,16]];
let potu=verify(geometry(P,T),'Potu_2610.08470',true);assert(potu.dim===41&&potu.LB===40&&potu.core.length>0);out.push(potu);
return out;

## Cubic actual output
[
  {
    "name": "chain0",
    "V": 4,
    "I": 1,
    "F": 3,
    "boundaryMinDegree": 3,
    "sigma": 0,
    "core": [],
    "weakCore": [],
    "dim": 12,
    "LB": 12,
    "cofactorRank": 7,
    "directRank": 18,
    "exact": false
  },
  {
    "name": "chain1",
    "V": 7,
    "I": 4,
    "F": 9,
    "boundaryMinDegree": 5,
    "sigma": 0,
    "core": [],
    "weakCore": [],
    "dim": 18,
    "LB": 18,
    "cofactorRank": 28,
    "directRank": 72,
    "exact": false
  },
  {
    "name": "chain2",
    "V": 10,
    "I": 7,
    "F": 15,
    "boundaryMinDegree": 7,
    "sigma": 0,
    "core": [],
    "weakCore": [],
    "dim": 24,
    "LB": 24,
    "cofactorRank": 49,
    "directRank": 126,
    "exact": false
  },
  {
    "name": "chain3",
    "V": 13,
    "I": 10,
    "F": 21,
    "boundaryMinDegree": 9,
    "sigma": 0,
    "core": [],
    "weakCore": [],
    "dim": 30,
    "LB": 30,
    "cofactorRank": 70,
    "directRank": 180,
    "exact": false
  },
  {
    "name": "chain4",
    "V": 16,
    "I": 13,
    "F": 27,
    "boundaryMinDegree": 11,
    "sigma": 0,
    "core": [],
    "weakCore": [],
    "dim": 36,
    "LB": 36,
    "cofactorRank": 91,
    "directRank": 234,
    "exact": false
  },
  {
    "name": "chain5",
    "V": 19,
    "I": 16,
    "F": 33,
    "boundaryMinDegree": 13,
    "sigma": 0,
    "core": [],
    "weakCore": [],
    "dim": 42,
    "LB": 42,
    "cofactorRank": 112,
    "directRank": 288,
    "exact": false
  },
  {
    "name": "chain6",
    "V": 22,
    "I": 19,
    "F": 39,
    "boundaryMinDegree": 15,
    "sigma": 0,
    "core": [],
    "weakCore": [],
    "dim": 48,
    "LB": 48,
    "cofactorRank": 133,
    "directRank": 342,
    "exact": false
  },
  {
    "name": "interior_triangle",
    "V": 6,
    "I": 3,
    "F": 7,
    "boundaryMinDegree": 3,
    "sigma": 0,
    "core": [],
    "weakCore": [],
    "dim": 16,
    "LB": 16,
    "cofactorRank": 21,
    "directRank": 54,
    "exact": false
  },
  {
    "name": "singular_strip",
    "V": 7,
    "I": 3,
    "F": 8,
    "boundaryMinDegree": 3,
    "sigma": 1,
    "core": [],
    "weakCore": [
      4
    ],
    "dim": 20,
    "LB": 20,
    "cofactorRank": 20,
    "directRank": 60,
    "exact": true
  },
  {
    "name": "Potu_2610.08470",
    "V": 18,
    "I": 15,
    "F": 31,
    "boundaryMinDegree": 7,
    "sigma": 0,
    "core": [
      0,
      1,
      2,
      5,
      6,
      7,
      8,
      9,
      11,
      12,
      13,
      14,
      15,
      16,
      17
    ],
    "weakCore": [
      0,
      1,
      2,
      5,
      6,
      7,
      8,
      9,
      11,
      12,
      13,
      14,
      15,
      16,
      17
    ],
    "dim": 41,
    "LB": 40,
    "cofactorRank": 104,
    "directRank": 269,
    "exact": true
  }
]
## Quadratic checker

const assert=(c,m='assert')=>{if(!c)throw Error(m)};
const abs=x=>x<0n?-x:x;
function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a}
function dir(P,u,v){let a=P[v][0]-P[u][0],b=P[v][1]-P[u][1],g=gcd(a,b);assert(g>0n);a/=g;b/=g;if(a<0n||a===0n&&b<0n){a=-a;b=-b;}return a+','+b}
function geometry(P,T){
 const map=new Map(), adj=P.map(()=>new Set());
 for(let [ti,tr] of T.entries()){
  assert(new Set(tr).size===3);let [u,v,w]=tr;
  let area=(P[v][0]-P[u][0])*(P[w][1]-P[u][1])-(P[v][1]-P[u][1])*(P[w][0]-P[u][0]);assert(area!==0n);
  for(let [a,b] of [[u,v],[v,w],[w,u]]){
   adj[a].add(b);adj[b].add(a);
   if(a>b)[a,b]=[b,a];let k=a+','+b;
   if(!map.has(k))map.set(k,{u:a,v:b,ts:[]});map.get(k).ts.push(ti);}
 }
 let edges=[...map.values()],bd=new Set();for(let e of edges){assert(e.ts.length<=2);if(e.ts.length===1){bd.add(e.u);bd.add(e.v);}}
 let I=[...P.keys()].filter(v=>!bd.has(v)),IE=edges.filter(e=>e.ts.length===2);
 assert(P.length-edges.length+T.length===1&&IE.length-T.length+1===I.length);
 return {P,T,adj,bd,I,IE,sigma:I.filter(v=>new Set([...adj[v]].map(u=>dir(P,v,u))).size===2).length};
}
function peel(G,strong=true){
 let B=new Set(),Z=new Set(),rounds=0,change=true;
 while(change){change=false;rounds++;
  for(let v of G.I){
   let d=new Map(),covered=new Set(),all=new Set();
   for(let u of G.adj[v]){
    let k=dir(G.P,v,u);all.add(k);
    let s=G.bd.has(u)||(strong&&Z.has(u));let weak=B.has(u);
    if(s||weak)covered.add(k);
    if(s||weak)d.set(k,Math.max(d.get(k)||0,s?2:1));
   }
   if(!B.has(v)&&[...d.values()].reduce((a,b)=>a+b,0)>=4){B.add(v);change=true;}
   if(B.has(v)&&!Z.has(v)&&covered.size>=Math.min(3,all.size)){Z.add(v);change=true;}
  }
 }
 return {B:[...B].sort((a,b)=>a-b),Z:[...Z].sort((a,b)=>a-b),rounds,core:G.I.filter(v=>!Z.has(v))};
}
const p=1000003;
const md=x=>{x%=p;return x<0?x+p:x};
const M=x=>Number((x%BigInt(p)+BigInt(p))%BigInt(p));
function inv(x){let r=1,k=p-2;while(k){if(k&1)r=md(r*x);x=md(x*x);k>>=1;}return r}
function rankmod(A){A=A.map(r=>r.map(M));let R=0;
 for(let j=0;j<(A[0]?.length||0)&&R<A.length;j++){
  let i=R;while(i<A.length&&!A[i][j])i++;if(i===A.length)continue;
  [A[i],A[R]]=[A[R],A[i]];
  let q=inv(A[R][j]);for(let h=j;h<A[R].length;h++)A[R][h]=md(A[R][h]*q);
  for(let i=R+1;i<A.length;i++)if(A[i][j]){let q=A[i][j];for(let h=j;h<A[i].length;h++)A[i][h]=md(A[i][h]-q*A[R][h]);}R++;
 }return R;
}
function rankexact(A){A=A.map(r=>r.slice());let R=0;
 for(let j=0;j<(A[0]?.length||0)&&R<A.length;j++){
  let i=R;while(i<A.length&&A[i][j]===0n)i++;if(i===A.length)continue;
  [A[i],A[R]]=[A[R],A[i]];
  for(let i=R+1;i<A.length;i++)if(A[i][j]!==0n){
   let a=A[R][j],b=A[i][j],g=gcd(a,b);a/=g;b/=g;
   for(let h=j;h<A[i].length;h++)A[i][h]=a*A[i][h]-b*A[R][h];
   let c=0n;for(let h=j+1;h<A[i].length;h++)c=gcd(c,A[i][h]);
   if(c>1n)for(let h=j+1;h<A[i].length;h++)A[i][h]/=c;
  }R++;
 }return R;
}
function cofactor(G){
 let A=Array.from({length:7*G.I.length},()=>Array(3*G.IE.length).fill(0n));
 let vi=new Map(G.I.map((v,i)=>[v,i]));
 for(let [ei,e] of G.IE.entries()){
  let [u,v]=[e.u,e.v],x=G.P[v][0]-G.P[u][0],y=G.P[v][1]-G.P[u][1],a=y,b=-x;
  let Q=[a*a,2n*a*b,b*b];
  for(let [z,sg] of [[u,1n],[v,-1n]])if(vi.has(z)){
   let vs=G.P[z];
   let coeffs=[[1n,0n,0n],[vs[0],1n,0n],[vs[1],0n,1n]];
   for(let [j,[c,g,h]] of coeffs.entries()){
    let vals=[...Q.map(t=>t*c),Q[0]*g,Q[1]*g+Q[0]*h,Q[2]*g+Q[1]*h,Q[2]*h];
    for(let k=0;k<7;k++)A[7*vi.get(z)+k][3*ei+j]=sg*vals[k];
   }
  }
 }
 return A;
}
// Direct piecewise polynomial continuity matrix, modular only. Multiply each
// row by harmless denominators by sampling edge t=0,1/3,2/3,1,
// with gradient normal at t=0,1/2,1.
function direct(G){
 let A=[],mons=[];for(let d=0;d<=3;d++)for(let i=0;i<=d;i++)mons.push([i,d-i]);
 function power(x,a){let z=1n;for(let i=0;i<a;i++)z=z*x%BigInt(p);return z}
 for(let e of G.IE){
  let X=G.P[e.u].map(x=>BigInt(M(x))),Y=G.P[e.v].map(x=>BigInt(M(x)));
  let nx=Y[1]-X[1],ny=X[0]-Y[0];
  function row(k,d,normal){
   let t=BigInt(md(k*inv(d))),x=(X[0]+t*(Y[0]-X[0]))%BigInt(p),y=(X[1]+t*(Y[1]-X[1]))%BigInt(p);
   let r=Array(10*G.T.length).fill(0n);
   for(let [h,[i,j]] of mons.entries()){
    let q=normal?(i?nx*BigInt(i)*power(x,i-1)*power(y,j):0n)+(j?ny*BigInt(j)*power(x,i)*power(y,j-1):0n):power(x,i)*power(y,j);
    r[10*e.ts[0]+h]=q;r[10*e.ts[1]+h]=-q;
   }A.push(r);
  }
  for(let k=0;k<=3;k++)row(k,3,false);for(let k=0;k<=2;k++)row(k,2,true);
 }
 return A;
}
function noColl(G){return G.adj.every((s,v)=>new Set([...s].map(u=>dir(G.P,v,u))).size===s.size)}
let seed=648241;
function rand(){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return seed>>>0}
function insert(P,T,idx){
 let tri=T[idx];
 for(let trial=0;trial<1000;trial++){
  let w=[1n+BigInt(rand()%13),1n+BigInt(rand()%13),1n+BigInt(rand()%13)],s=w.reduce((a,b)=>a+b),n=P.length;
  let PP=P.map(([x,y])=>[s*x,s*y]);PP.push([0,1].map(h=>w.reduce((z,v,i)=>z+v*P[tri[i]][h],0n)));
  let [a,b,c]=tri,TT=T.filter((_,i)=>i!==idx).concat([[a,b,n],[b,c,n],[c,a,n]]);
  let G=geometry(PP,TT);if(noColl(G))return [PP,TT];
 }
 throw Error('insertion failed')
}
function chains(s){
 let P=[[0n,0n],[12n,0n],[0n,12n]],T=[[0,1,2]];[P,T]=insert(P,T,0);
 for(let [a,b] of [[0,1],[1,2],[0,2]])for(let j=0;j<s;j++){
  let i=T.findIndex(t=>t.includes(a)&&t.includes(b));assert(i>=0);[P,T]=insert(P,T,i);
 }
 return geometry(P,T);
}
function tripleCycle(){
 let P=[[0n,0n],[12n,0n],[0n,12n]],T=[[0,1,2]];
 [P,T]=insert(P,T,0);[P,T]=insert(P,T,T.findIndex(t=>t.includes(0)&&t.includes(1)&&t.includes(3)));
 [P,T]=insert(P,T,T.findIndex(t=>t.includes(1)&&t.includes(3)&&t.includes(4)));
 return geometry(P,T)
}
function verify(G,name,exact=false){
 let P=peel(G),W=peel(G,false),C=cofactor(G),r=rankmod(C),R=exact?rankexact(C):r;
 let dim=10+3*G.IE.length-R,LB=10*G.T.length-7*G.IE.length+3*G.I.length+G.sigma;
 let rd=rankmod(direct(G));assert(10*G.T.length-rd===dim);
 if(!P.core.length)assert(dim===LB);
 return {name,V:G.P.length,I:G.I.length,F:G.T.length,boundaryMinDegree:Math.min(...[...G.bd].map(v=>G.adj[v].size)),sigma:G.sigma,core:P.core,weakCore:W.core,dim,LB,cofactorRank:R,directRank:rd,exact};
}

function qverify(G,name){
 let C=cofactor(G).filter((r,i)=>i%7<3).map(r=>r.filter((x,j)=>j%3===0));
 let r=rankexact(C),dim=6+G.IE.length-r,LB=6*G.T.length-5*G.IE.length+3*G.I.length+G.sigma;
 // independent degree2 continuity
 let A=[],mons=[];for(let d=0;d<=2;d++)for(let i=0;i<=d;i++)mons.push([i,d-i]);
 function pow(x,a){return x**BigInt(a)}
 for(let e of G.IE){
 let X=G.P[e.u],Y=G.P[e.v],nx=Y[1]-X[1],ny=X[0]-Y[0];
 for(let [k,d,normal] of [[0,2,false],[1,2,false],[2,2,false],[0,1,true],[1,1,true]]){
 let z=BigInt(d),x=BigInt(d-k)*X[0]+BigInt(k)*Y[0],y=BigInt(d-k)*X[1]+BigInt(k)*Y[1],r=Array(6*G.T.length).fill(0n);
 for(let [h,[i,j]] of mons.entries()){
 let q=normal?((i?nx*BigInt(i)*pow(x,i-1)*pow(y,j):0n)+(j?ny*BigInt(j)*pow(x,i)*pow(y,j-1):0n))*z**BigInt(3-i-j):pow(x,i)*pow(y,j)*z**BigInt(2-i-j);
 r[6*e.ts[0]+h]=q;r[6*e.ts[1]+h]=-q;
 }A.push(r);
 }}
 let rd=rankmod(A);assert(6*G.T.length-rd===dim);
 return {name,dim,LB,rank:r,directRank:rd};
}
let out=[];for(let i=0;i<=6;i++)out.push(qverify(chains(i),'chain'+i));
let P=[[0n,0n],[12n,0n],[0n,12n]],T=[[0,1,4],[0,4,3],[1,2,5],[1,5,4],[2,0,3],[2,3,5],[3,4,5]];
let hit=null;
for(let x=1;x<11&&!hit;x++)for(let y=1;x+y<12&&!hit;y++){
 let PP=P.concat([[x,y],[12-x-y,x],[y,12-x-y]].map(z=>z.map(BigInt)));
 if(new Set(PP.map(z=>z.join(','))).size!==6)continue;
 let areas=T.map(([a,b,c])=>(PP[b][0]-PP[a][0])*(PP[c][1]-PP[a][1])-(PP[b][1]-PP[a][1])*(PP[c][0]-PP[a][0]));
 if(areas.some(a=>a<=0n))continue;
 let G=geometry(PP,T);if(!noColl(G))continue;
 let r=qverify(G,'nested_triangle');
 if(r.dim>r.LB)hit={P:PP.map(z=>z.map(String)),T,r};
}
return {out,hit};
## Quadratic actual output
{
  "out": [
    {
      "name": "chain0",
      "dim": 6,
      "LB": 6,
      "rank": 3,
      "directRank": 12
    },
    {
      "name": "chain1",
      "dim": 6,
      "LB": 6,
      "rank": 12,
      "directRank": 48
    },
    {
      "name": "chain2",
      "dim": 6,
      "LB": 6,
      "rank": 21,
      "directRank": 84
    },
    {
      "name": "chain3",
      "dim": 6,
      "LB": 6,
      "rank": 30,
      "directRank": 120
    },
    {
      "name": "chain4",
      "dim": 6,
      "LB": 6,
      "rank": 39,
      "directRank": 156
    },
    {
      "name": "chain5",
      "dim": 6,
      "LB": 6,
      "rank": 48,
      "directRank": 192
    },
    {
      "name": "chain6",
      "dim": 6,
      "LB": 6,
      "rank": 57,
      "directRank": 228
    }
  ],
  "hit": {
    "P": [
      [
        "0",
        "0"
      ],
      [
        "12",
        "0"
      ],
      [
        "0",
        "12"
      ],
      [
        "2",
        "5"
      ],
      [
        "5",
        "2"
      ],
      [
        "5",
        "5"
      ]
    ],
    "T": [
      [
        0,
        1,
        4
      ],
      [
        0,
        4,
        3
      ],
      [
        1,
        2,
        5
      ],
      [
        1,
        5,
        4
      ],
      [
        2,
        0,
        3
      ],
      [
        2,
        3,
        5
      ],
      [
        3,
        4,
        5
      ]
    ],
    "r": {
      "name": "nested_triangle",
      "dim": 7,
      "LB": 6,
      "rank": 8,
      "directRank": 35
    }
  }
}