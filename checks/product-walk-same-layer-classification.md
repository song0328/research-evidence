# Complete classification of continuous-time same-layer hitting dominance in Cartesian graph products

## Primary prior/scope
Olle Häggström, *On a Conjecture of Bollobás and Brightwell Concerning Random Walks on Product Graphs*, Combinatorics, Probability and Computing 7 (1998) 397–401, DOI https://doi.org/10.1017/S0963548398003605. Publisher primary abstract explicitly proves same-layer hitting dominance for layer K2, extends to complete graphs and cycles. Full article PDF inaccessible in tool, so do not claim it explicitly posed the all-layer classification. Author 2003 survey *Probability on bunkbed graphs*, Sec2.1 https://paperzz.com/doc/7357699/probability-on-bunkbed-graphs (public author's manuscript text), clarifies discrete-time fails and CT K2 solved. Original Bollobás–Brightwell 1996/97 product resistances paper https://digitalcommons.memphis.edu/facpubs/5572/ concerns probability of reaching same copy before other, distinct from stochastic comparison of individual hitting times. Search for product walk-regular, vertex-transitive extension and explicit TrureTuring yielded no all-layer theorem; firstness unverified. This new theorem characterizes the natural full extension of an established result; not claiming resolution of an explicitly named open conjecture if not confirmed. Entirely distinct from bond-percolation bunkbed conjecture already false.

## Theorem
Let H be a finite connected simple undirected graph. Continuous-time walk jumps along each edge at rate 1. For every finite connected graph G, a,b∈V(G), x,y∈V(H), t≥0, let τ_{b,z} be first hit on (b,z) in G Cartesian H starting at (a,x). Then
   P(τ_{b,x}≤t) ≥ P(τ_{b,y}≤t)
holds for all these choices iff H is walk-regular (i.e. number of closed walks of each length starting at v independent of v). In particular covers all vertex-transitive and all nontransitive walk-regular graphs, and fails for some base PATH for every connected H not walk-regular, even regular H. Also for each walk-regular H same comparison holds for any finite deterministic observation schedule of the product (hit at some prescribed sample, not just before a time), and in sufficiency base G can be arbitrary independent finite-state CT Markov chain.

## 1. Characterization by heat kernel
Let A_H adjacency, D_H diagonal degree and L_H=D_H−A_H. Heat kernel K_H(s)=exp(−sL_H) symmetric PSD, strictly positive definite for finite s≥0. Constant diagonal at every s is equivalent to walk-regular: if constant, s derivative at0 yields all degrees equal, then K=e^(−d_H s)e^(s A_H) and all Taylor coefficients of e^(s A_H) diagonal constant. Conversely closed walk equality implies regular by length2 and the same expansion. For equal diagonal, K_H(s)(x,y)≤sqrt(K_H(s)(x,x)K_H(s)(y,y))=K_H(s)(x,x) by PSD.

## 2. Sufficiency by last observed hit
Product generator is sum of independent coordinate generators, so transition is product p^G_s(a,b) K_H(s)(x,z). Fix sample times 0≤t_1<...<t_q. For target v=(b,z), define w_i(v)=P_v(no visits to v at future sample lags t_j−t_i, j>i). In particular w_q=1. Last-hit disjoint decomposition and Markov rule give
   w_i(v)=1−Σ_{j>i} p_{t_j−t_i}(v,v) w_j(v).
All are nonnegative by definition. Product return probability p^G(s)(b,b)K_H(s)(z,z) is independent of z by heat-diagonal condition. Backward recursion proves all w_i((b,z)) identical for z. Last-hit decomposition again gives probability of any sampled hit starting at (a,x):
   Σ_i p^G_{t_i}(a,b) K_H(t_i)(x,z) w_i((b,z)).
Each coefficient multiplying K_H is nonnegative and z-independent, so z=x dominates z=y by heat PSD inequality. No independence between sampled times assumed. Take nested dyadic partition of [0,t], including t, and monotone limit. Finite-state CT paths have finitely many jumps a.s. on compact time and positive holding interval after any hit before t; a hit exactly at t is included by endpoint. Thus sampled hit event increases to full hit event a.s. and stochastic dominance follows.

## 3. Necessity for every nonwalkregular H using paths only
Since heat diagonal not constant, choose x,y so δ(s)=K_H(s)(x,x)−K_H(s)(y,y) has first nonzero Taylor coefficient positive (exchange labels if needed). Analyticity yields integer q≥1 and constants c,η>0 with δ(s)≥c s^q for 0≤s≤η. Also |δ(s)|≤1. For any base path G_N of N edges with endpoints a,b, b has degree1; probability of no jump through time s is e^(−s), so p^G_N_s(b,b)≥e^(−s). Define product resolvent at λ>0:
   R_{λ,N}(u,v)=∫_0^∞ e^(−λs) p^G_N_s(u_G,v_G) K_H(s)(u_H,v_H) ds.
Denominators D_x(N)=R((b,x),(b,x)), D_y(N)=R((b,y),(b,y)). Since δ positive on [0,η],
   D_x(N)−D_y(N) ≥ c∫_0^η e^(−(λ+1)s) s^q ds − ∫_η^∞ e^(−λs)ds.
For λ+1≥1/η, first integral ≥ c e^(-1)/[(q+1)(λ+1)^(q+1)] by restricting to s≤1/(λ+1); tail=e^(−λη)/λ. Choose fixed sufficiently large λ so their difference γ>0. Uniform in all N≥1. Each denominator ≤1/λ. Thus D_x/D_y ≥1+λγ>1 (D_y positive).

Next fix this λ and let N grow. Let I_N=∫_0∞ e^(−λs) p^G_N_s(a,b)ds>0. For every fixed T>0, fraction of this measure on [0,T] tends zero. Proof via path uniformization at rate2. To travel N edges requires at least N Poisson opportunities. For s≤T, p_s(a,b)≤P(Poisson(2T)≥N)≤(2T)^N/N! by factorial-moment Markov inequality (E binom(Z,N)=(2T)^N/N!). Thus integral over [0,T] ≤T(2T)^N/N!. For s∈[N,N+1], the probability exactly N opportunities with every move forward is e^(−2s)(2s)^N/N!·(1/2)^N = e^(−2s)s^N/N! (endpoint no-jump ideal represented by self loops in uniformization, forward always rate1); hence I_N≥ e^(−(λ+2)(N+1)) N^N/N!. Ratio ≤T e^((λ+2)(N+1))(2T/N)^N→0. H finite connected symmetric CT implies K_H(s)(x,z)→1/|H| uniformly in x,z as s→∞ (spectral expansion, unique zero eigenvalue). Therefore for z=x or y,
   R((a,x),(b,z))/I_N →1/|H|.
Indeed split measure into s≤T negligible and s>T, where H kernel uniformly near stationary value. Ratio of the two numerators tends 1. For N large enough it is <1+λγ≤D_x/D_y.

Resolvent first-hit identity: R(u,v)= E_u[e^(−λτ_v)] R(v,v), by strong Markov property at first hit, zero occupation before hit, change of integration variable and Fubini. Hence for sufficiently large N,
   E[e^(−λτ_{b,x})] < E[e^(−λτ_{b,y})].
If CDF of same layer were everywhere ≥ other, this would be impossible because E e^(−λτ)=∫_0∞ λ e^(−λ t)P(τ≤t)dt, by Tonelli (also if hit infinite). Consequently some finite t strictly violates the proposed same-layer dominance. Thus every nonwalkregular H fails, even with base a path. This is a genuine full iff and not merely observation schedule necessity.

## 4. Actual positive nontransitive example
Take 16-vertex rook graph R on Z4×Z4, same row or column adjacency, and Shrikhande graph S Cayley on Z4×Z4 with generators (±1,0),(0,±1),(1,1),(−1,−1). Both strongly regular parameters (16,6,2,2); adjacency satisfies A²=4I+2J. Exact checks all 512 pairs, hence equal diagonal powers and same spectra. R has 8 K4s (row and column); S none (exact 1820 candidate quadruples), so not isomorphic. Join the two via all interblock edges. Connected graph J has degree22, not vertex-transitive because complement consists of two connected nonisomorphic components (complements of R,S; complement SRG parameters (16,9,4,6) ensure connected). It is walk-regular: split vector space into each block's orthogonal-to-ones subspace and two-dimensional block-constant subspace. On orthogonal subspaces adjacency restricts to A_R or A_S; equal diagonal projector contributions since both SRG with same parameters, while 2×2 constant subspace matrix symmetric under swap of blocks. Consequently diagonal adjacency powers agree. This example is outside all vertex-transitive layers.

## 5. Exact controls and examples
Negative controls via Bareiss integer elimination of resolvent (λI+L_product) inverse columns and exact rational residual identity. λ=1. Layer H=P3 x=0 leaf,y=1 center, base path length4 (P5), exact transform difference −73304285/379023399522. For regular connected H obtained from two disjoint K4s on blocks {0,1,2,3},{4,5,6,7} removing edges 01,45, adding 04,15, x=2 non-port,y=0 port, layer is cubic; base path length10 (P11), strict transform reversal exact as below. Fourteen path-length instances in total, first negative in each tested λ=1 sequence (not global minimality). A transform reversal certifies existence of some actual time, not explicit t. Positive controls independent of resolvent, on cube, Petersen, rook, Shrikhande, join graph, exact lazy kernel P=(I+A/d)/2 (PSD) at integer samples times1..6, all 63 nonempty observation schedules and all start/target choices, direct killed-chain recursion 107100 comparisons PASS; diagonal powers constant through6. These are exact discrete-sampled analogue checks, not simulation of arbitrary CT time. The main theorem hand proof does that.

Negative replay code (function body):
```js

function gcd(a,b){while(b){[a,b]=[b,a%b]}return a<0n?-a:a}
function f(a,b=1n){a=BigInt(a);b=BigInt(b);let g=gcd(a,b);if(b<0n)g=-g;return [a/g,b/g]}
const sub=(a,b)=>f(a[0]*b[1]-b[0]*a[1],a[1]*b[1]),mul=(a,b)=>f(a[0]*b[0],a[1]*b[1]),div=(a,b)=>f(a[0]*b[1],a[1]*b[0]);
function solve(A,b){let n=A.length,M=A.map((r,i)=>r.map(BigInt).concat([BigInt(b[i])]));let prev=1n;for(let k=0;k<n-1;k++){let p=M[k][k];if(p<=0n)throw 'pivot';for(let i=k+1;i<n;i++){for(let j=k+1;j<=n;j++){let v=M[i][j]*p-M[i][k]*M[k][j];if(v%prev)throw 'division';M[i][j]=v/prev}M[i][k]=0n}prev=p}let x=Array(n);for(let i=n-1;i>=0;i--){let v=f(M[i][n]);for(let j=i+1;j<n;j++)v=sub(v,mul(f(M[i][j]),x[j]));x[i]=div(v,f(M[i][i]))}for(let i=0;i<n;i++){let v=f(b[i]);for(let j=0;j<n;j++)if(A[i][j])v=sub(v,mul(f(A[i][j]),x[j]));if(v[0])throw 'residual'}return x}
function adj(n,E){let a=Array.from({length:n},()=>[]);for(let [i,j] of E){a[i].push(j);a[j].push(i)}return a}
function hit(N,H,lambda,x,y){let h=H.length,n=(N+1)*h,A=Array.from({length:n},()=>Array(n).fill(0));for(let i=0;i<=N;i++)for(let j=0;j<h;j++){let v=i*h+j,nb=H[j].map(z=>i*h+z);if(i>0)nb.push(v-h);if(i<N)nb.push(v+h);A[v][v]=lambda+nb.length;for(let w of nb)A[v][w]=-1}function lookup(j){let t=N*h+j,b=Array(n).fill(0);b[t]=1;let r=solve(A,b);return div(r[x],r[t])}let a=lookup(x),b=lookup(y);return {a,b,diff:sub(a,b)}}
let K4E=[];for(let off of [0,4])for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)if(i!==0||j!==1)K4E.push([off+i,off+j]);K4E.push([0,4],[1,5]);
let tests=[],graphs=[{name:'P3',H:adj(3,[[0,1],[1,2]]),x:0,y:1},{name:'cubic switched K4s',H:adj(8,K4E),x:2,y:0}];let count=0;
for(let g of graphs){for(let N=1;N<=20;N++){let r=hit(N,g.H,1,g.x,g.y);count++;if(r.diff[0]<0n){tests.push({g:g.name,N,hitX:r.a.map(String).join('/'),hitY:r.b.map(String).join('/'),diff:r.diff.map(String).join('/')});break}}}
return {tests,count};
```
Actual output:
```json
{
  "tests": [
    {
      "g": "P3",
      "N": 4,
      "hitX": "72481/4210529",
      "hitY": "1567/90018",
      "diff": "-73304285/379023399522"
    },
    {
      "g": "cubic switched K4s",
      "N": 10,
      "hitX": "2242456478225756040/80591334006059592916789",
      "hitY": "659975226797350404723511566/23613541036072445390090419001777",
      "diff": "-235945868359811634674427081692281696116588598494/1903046772703908940632028222398206719513421041204134053"
    }
  ],
  "count": 14
}
```
Positive replay code:
```js

function adj(n,edges){let A=Array.from({length:n},()=>Array(n).fill(0));for(let [u,v] of edges){A[u][v]=A[v][u]=1}return A}
function matMul(A,B){let n=A.length;return Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>{let sum=0n;for(let k=0;k<n;k++)sum+=A[i][k]*B[k][j];return sum}))}
function rookShr(){let R=[],S=[];for(let u=0;u<16;u++)for(let v=u+1;v<16;v++){let [a,b]=[u>>2,u%4],[c,d]=[v>>2,v%4],x=(c-a+4)%4,y=(d-b+4)%4;if(a===c||b===d)R.push([u,v]);if([[1,0],[3,0],[0,1],[0,3],[1,1],[3,3]].some(([i,j])=>i===x&&j===y))S.push([u,v])}return [adj(16,R),adj(16,S)]}
let [R,S]=rookShr(),J=Array.from({length:32},(_,i)=>Array.from({length:32},(_,j)=>i<16&&j<16?R[i][j]:i>=16&&j>=16?S[i-16][j-16]:1));
for(let A of [R,S])for(let i=0;i<16;i++)for(let j=0;j<16;j++){let q=A[i].reduce((s,v,k)=>s+v*A[j][k],0);if(q!==(i===j?6:2))throw 'SRG'}
function k4(A){let q=0,n=A.length;for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)for(let c=b+1;c<n;c++)for(let d=c+1;d<n;d++)if(A[a][b]&&A[a][c]&&A[a][d]&&A[b][c]&&A[b][d]&&A[c][d])q++;return q}
let ks=[k4(R),k4(S)];if(ks[0]===ks[1])throw 'isomorphism not separated';
let C=adj(8,Array.from({length:8},(_,i)=>[0,1,2].map(j=>[i,i^(1<<j)])).flat()),PE=[];for(let i=0;i<5;i++){PE.push([i,(i+1)%5],[i,i+5],[i+5,(i+2)%5+5])}let P=adj(10,PE);
let schedules=0,comp=0;for(let A of [C,P,R,S,J]){let n=A.length,d=A[0].reduce((a,b)=>a+b),D=BigInt(2*d),K=A.map((r,i)=>r.map((v,j)=>BigInt(i===j?d:v))),pow=[Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>BigInt(i===j)))];for(let k=1;k<=6;k++){pow[k]=matMul(pow[k-1],K);if(pow[k].some((row,i)=>row[i]!==pow[k][0][0]))throw 'diag'}
for(let mask=1;mask<64;mask++){let ts=[];for(let k=1;k<=6;k++)if(mask>>(k-1)&1)ts.push(k);schedules++;for(let x=0;x<n;x++){function nohit(y){let v=Array(n).fill(0n);v[x]=1n;let tprev=0;for(let t of ts){let w=Array(n).fill(0n);for(let i=0;i<n;i++)for(let j=0;j<n;j++)w[j]+=v[i]*pow[t-tprev][i][j];w[y]=0n;v=w;tprev=t}return v.reduce((a,b)=>a+b)}let a=nohit(x);for(let y=0;y<n;y++){if(a>nohit(y))throw 'dominance';comp++}}}}
return {k4:ks,schedules,comp};
```
Actual output {"k4":[8,0],"schedules":315,"comp":107100}.

## Prior-work and claim scope
Häggström 1998 primary abstract explicitly covers K2, complete graphs, cycles. Full article inaccessible, so not claim new named open problem. Here full iff walk-regular and nonwalkregular base paths via exact resolvent argument; prior priority unconfirmed.

Only edge-rate-one continuous time; not discrete time or bond percolation; earlier article full text unavailable.
