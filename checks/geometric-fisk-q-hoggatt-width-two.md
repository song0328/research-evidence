# Geometric Fisk transform and q-Hoggatt width-two interlacing
Proof dated 2026-12-24. Scope and prior-art review refreshed 2026-12-27. This is a mathematical proof note with reproducible exact checks, not peer review or historical-priority certification.

## Primary sources and scope
- Steve Fisk, [Questions about determinants and polynomials](https://arxiv.org/html/0808.1850v1), Question 3, 2008: whether contiguous coefficient Toeplitz minors of every positive-coefficient negative-real-rooted polynomial yield another such polynomial, any square size d+1. Our result answers this for geometric progression alphabets, *all lengths and all square sizes*. Arbitrary alphabets remain open.
- Evidence Press [Exact deletion interlacing for Fisk's Toeplitz-minor transform through five variables](https://evidencepress.org/releases/fisk-toeplitz-deletion-interlacing-through-five/), DOI 10.5281/zenodo.22233444, v0.3.0-candidate: width3, arbitrary positive alphabets through 5; first three leading Bezout minors degree6; arbitrary positive full family still open. Its [RESEARCH_STATUS.md](https://raw.githubusercontent.com/ipitchford/fisk-toeplitz-deletion-interlacing-through-five/main/RESEARCH_STATUS.md) credits equal-alphabet theorem (Yoshida), notes Schur-positivity route fails. No geometric theorem found there.
- Jiang Zeng [Two q-Deformations of Narayana Polynomials: Rogers Moments, Hankel Positivity, and q-Narayana Kernels](https://arxiv.org/html/2610.28691v2), v2 Nov 2026 equations1.3,8.1–8.3 identify kernel and q-Hoggatt products; Thm9.2 proves simple negative roots of gapped two-factor kernel; Thm9.3 proves strict interlacing after n-dependent normalization; §8 explicitly leaves original unscaled interlacing separate. We give elementary q-difference proof of strict q and q² separation, prove the unscaled interlacing assertion in this kernel family, and transfer to all widths by q-convolution. Zeng already proves ordinary real-rootedness for two-factor kernel; do not claim this prior result as novel.
- Hanqian Fang, Candice X.T. Zhang, James J.Y. Zhao, [Analytic properties arising from the Baxter numbers](https://arxiv.org/html/2505.05873v1), JMAA 561 (2026), 130615, DOI 10.1016/j.jmaa.2026.130615. Conjecture 4.1 asks whether (q,t)-Hoggatt sums of widths m=2,3 are Sturm sequences for positive integers q, checked by authors only q≤10,n≤15. Prior Thm1.2 proves all widths q=1. We prove the width-two subclass for all positive real q; width3 adjacent interlacing not proved here, but all its rows real-rooted, with stronger log-mesh. 
- Classical principal specialization hook-content and dual Jacobi-Trudi; Martin Lamprecht [Suffridge's convolution theorem for polynomials and entire functions having only real zeros](https://arxiv.org/abs/1210.1102), Adv. Math. 289 (2016) DOI 10.1016/j.aim.2015.10.016; preprint §2, Eq.(2), Theorems29,30,31(a)(b) give weighted q-convolution preserving strict log separation for same-sign roots and strict ordinary interlacing. Primary source consulted exact v1 PDF lines 304–315, 2125–2156, 2533–2595.
- Targeted prior searches included AIRR, EvidencePress, aiXiv, Zenodo, TrureTuring, LuminaryOddities, "Fisk geometric/principal specialization", "q-Hoggatt real-rooted", "q-separated Narayana". TrureTuring Fisk question10 counterexample is a distinct bivariate question (not relevant to Q3); LuminaryOddities LO-2026-0535 q-super Narayana log-concavity and LO-2026-0636 normalized q-Narayana transformation are different. Fang paper and Zeng §8 explicitly distinguish prior q-log-concavity from all-order root results. No exact all-width geometric result or unscaled-width2 proof found in targeted search; not exhaustive, no firstness claim.

## 1. Statements
Let n,r≥1, a>0, q>0, alphabet ρ=(a,aq,...,aq^{n−1}). Let e_j be elementary symmetric polynomials in ρ, e_j=0 for j<0 or j>n. Let
    F_{n,r}(t;q,a)=sum_{k=0}^n t^k det[e_{k-i+j}]_{i,j=1}^r.
Then all n zeros are negative real for every n,r,a,q. For q≠1, simple. Stronger, put p=min(q,1/q)<1, and write absolute root magnitudes 0<b_1<...<b_n. For r≥2, b_{i+1}/b_i>p^{−2}; for r=1 geometric equality b_{i+1}/b_i=p^{−1}. q=1,r=1 has repeated roots; q=1, r≥2 strict real roots known from Fang Thm1.2. Scaling a rescales t by a^r and preserves ratios.

The second theorem: for q∈(0,1), θ>−1, define h_n^θ with coefficients
    K_{n,k}^θ = q^{k(k−1)} {n choose k}_q (q^{θ+1};q)_n /
                    [(q^{θ+1};q)_k(q^{θ+1};q)_{n-k}].
Then all zeros are strictly q²-log separated and negative; unscaled h_{n−1}^θ strictly interlaces h_n^θ for all n≥1 (constant h0 harmless). The same strict interlacing holds for h_{n−1}^θ(q² t) and h_n^θ (other geometric endpoint deletion). Under q inversion, unscaled interlacing continues to q>1; at q=1 classical Jacobi gives real simple roots, and for θ=1 unscaled interlacing follows from prior Fang. Hence width2 case of Fang Conjecture4.1 (all positive integer q, all n) is proved, stronger real q. Width3 root reality only, not adjacent interlacing.

## 2. Elementary strict q-separation for all gapped two-factor kernels
Set c=q^θ, so c>0 and cq<1. Let T act on t by h(t)→h(qt). From consecutive coefficient ratio (k=1..n)
    (1−q^k)(1−cq^k)K_k = q^{2k−2}(1−q^{n−k+1})(1−cq^{n−k+1})K_{k−1}.
At k=0 both sides zero; at k=n+1 RHS zero as 1−q^0=0. Therefore the exact identity
    (1−T)(1−cT)h(t) = t(T−q^n)(T−cq^n)h(t)
or equivalently
    (1−cq^{2n}t)h(t) − (1+c)(1−q^n t)h(qt) + (c−t)h(q²t)=0.       (A)
At any shared negative zero of h(t) and h(qt), (A) forces h(q²t)=0 since c−t>0. Repeat at qt to obtain infinitely many zeros tending to 0, impossible since h(0)=1. Thus no negative shared root for q-shift. 
For fixed θ>−1,n, as q→0 each K_k/q^{k(k−1)}→1 (each q-Pochhammer factor tends 1). For k=1..n and constant A>0, evaluate at t=−A q^{−2(k−1)} and multiply by q^{k(k−1)}. Terms indexed j=k−1,k have exponent zero; every other exponent≥2. Limit (-A)^{k−1}(1−A). At A=1/2 and2 signs are opposite. Therefore for all sufficiently small q each root magnitude b_k lies between (1/2)q^{−2(k−1)} and 2q^{−2(k−1)}. These intervals are disjoint, n roots exhaust the degree and are simple. Adjacent magnitudes ratio >q^{−2}/4>q^{−1} for q<1/4.
Now let S⊂(0,1) be parameters with n negative roots strictly q-log separated. Nonempty by preceding; open by simple-root continuity. Also relatively closed: for q_j→q0∈(0,1), coefficients continuous, constant term 1 and leading coefficient positive at q0 (and bounded over compact neighborhoods). Roots remain finite and away from 0; limits negative with adjacent ratio≥1/q0>1, hence simple. Equality of the ratio would give shared negative root for h(t),h(qt) prohibited by (A). Thus S closed. Connectedness proves for all q. This does not need Zeng's ordinary real-root proof.

## 3. Stronger q² separation and unscaled interlacing
(A) also forbids any shared negative zero of h(t),h(q²t), since middle coefficient −(1+c)(1−q^n t)≠0 would force shared h(qt). 
As q→1 with θ fixed, coefficients tend to the classical
    h_n^θ(1;t)={}_2F_1(−n,−n−θ;θ+1;t).
By standard Pfaff transformation it equals (positive constant)·(1−t)^n P_n^{(θ,θ)}((1+t)/(1−t)); the Jacobi polynomial has n simple roots in (−1,1) for θ>−1, yielding n simple negative roots. This is standard classical Jacobi orthogonality; no q-root conjecture used. Thus close enough to q=1 root ratios exceed 1/q² (positive gaps vs factor approaching1). By same open-closed argument as §2 for q² and no shared q²-shift root, strict q² separation holds on all (0,1).
For unscaled adjacent rows, let h=h_n^θ and g=h_{n−1}^θ. Comparing coefficients directly gives
    (1−q^n)(1−cq^n)g(t) = (1−q^n T^{-1})(1−cq^n T^{-1})h(t). (B)
Indeed ratio K_{n−1,k}/K_{n,k}=(1−q^{n-k})(1−cq^{n-k}) /[(1−q^n)(1−cq^n)], valid k≤n−1, and zero at k=n. At a negative root t of h, apply (A) to t/q²:
    h(t/q²) = [(1+c)(1−q^{n−2}t)/(1−cq^{2n−2}t)] h(t/q).
Substitute in (B), using h(t)=0. Expanding numerator:
    −q^n(1+c)(1−cq^{2n−2}t)+c q^{2n}(1+c)(1−q^{n−2}t)
    = −q^n(1+c)(1−cq^n)
after cancellation of t-terms. Thus
    g(t) = −q^n(1+c) h(t/q)/[(1−q^n)(1−cq^{2n−2}t)].      (C)
All denominator factors positive; coefficient is strictly negative. Strict q separation ensures h(t/q) lies in successive root gaps (and exterior gap after largest magnitude), so signs alternate at consecutive roots t. Then g signs alternate; by IVT g has n−1 distinct real zeros strictly between consecutive h zeros, exhausting degree. n=1 constant g positive, interlacing convention valid.
Coefficient symmetry K_{n,n-k}/K_{n,k}=q^{(n−1)(n−2k)}. Therefore reciprocation t→q^{−2(n−1)}/t leaves h root set invariant, and maps g root set to that of g(q² t), since g reciprocal scale is q^{−2(n−2)}. Reciprocal map reverses order on negative line, preserving interlacing. Thus g(q²t) also strictly interlaces h. For q>1, write p=1/q; q-Pochhammer inversion gives h_n^θ(q,t)=h_n^θ(p,p^{−2(n−1)}t). After common rescaling t by p^{2(n−1)}, the preceding row becomes h_{n−1}^θ(p,p²t), already proved interlacing. q=1,θ=1 unscaled prior known. This proves the unscaled width-two q-Hoggatt assertion for all positive real q, not merely normalized interlacing.

## 4. Transfer all rectangular widths via q-convolution
Set a=1 first. Dual Jacobi-Trudi: F_{n,r} coefficients equal Schur specialization s_{(r^k)}(1,q,...,q^{n−1}). Hook-content evaluation gives
    c_k=q^{r k(k−1)/2} ∏_{j=0}^{r−1} D_j(k),
    D_j(k)=(q;q)_{n+j}(q;q)_j/[(q;q)_{k+j}(q;q)_{n−k+j}].
For a≠1, Schur homogeneity degree rk gives multiplier a^{rk} (t→a^r t). For q=1 evaluate limits; known ordinary Hoggatt all widths. For q>1 reverse alphabet and scale q^{n−1}, reducing to p=1/q.
For 0<q<1, define E_k=q^{k(k−1)/2}D_0(k), the coefficients of R_n(q;t)=∏_{j=0}^{n−1}(1+q^j t), the exact normalization in Lamprecht Eq.(2) and weighted convolution definition. Define (f *_q^n g) coefficientwise as f_k g_k/E_k. Lamprecht Theorem31(b) preserves same-sign strict q-separated zeros for convolution of two such degree≤n polynomials. Equivalently strict classes N_n(q) and normalized coefficient multipliers (the paper has overbars for closed classes; both inputs here strict). 
For integer θ=j≥1, K_k^j=q^{k(k−1)}D_0(k)D_j(k)=E_k*[q^{k(k−1)/2}D_j(k)] by Zeng Eq.(8.2). Therefore width r≥2 polynomial is precisely
    F_{n,r}=h_n^1 *_q^n h_n^2 *_q^n ... *_q^n h_n^{r−1}.
For r=2 this is h_n^1; r=1 R_n. This is exact coefficient identity (power of q and D_0 cancel in r−2 divisions). By §2 and Lamprecht, all roots negative simple, strict q-separated. More strongly, §3 each kernel strict q²-separated. For such f, f(t) and f(q²t) strictly alternate; both are in strict q-separated class R_n(q). Lamprecht Thm30 preserves strict ordinary interlacing when convolving by g in strict negative q-separated class, not extremal. Pick correct order, both are eligible, with nonproportional different root sets for n≥1. Convolution commutes with t→q²t on one argument coefficientwise. Therefore output and shifted output strictly interlace, implying output strict q² separation. Induct on r−1. r=1 geometric roots exactly q-separated, no strict q² claim. This proves full geometric Fisk subclass.
No arbitrary alphabet theorem, no adjacent-degree Sturm theorem for width≥3. 
Hoggatt correspondence: plane partitions in k×(n−k)×r box have q-generating product ∏_{i=1}^k∏_{j=1}^{n−k}(1−q^{i+j+r−1})/(1−q^{i+j−1})=∏_{j=0}^{r−1}D_j(k) by telescoping (MacMahon). Fang H_{n+1}^{[r]}(q,t) adds q^{r binom(k+1,2)}, hence exactly F_{n,r}(q^r t). For fixed q,r this rescaling is common across n. Thus width2 Sturm conjecture is exactly settled by §3, width3 real-rootedness established and all r≥1 real-rootedness established. Do not say m=3 Sturm proven.

## 5. Exact checkers and output
Standalone JS, native evaluation executed, BigInt rational arithmetic only. Independent pathways: geometric alphabet scaled by denominator b^{n−1}, elementary symmetric coefficients then r×r dual Jacobi-Trudi via fraction-free Bareiss, compared coefficient by coefficient to hook-content and q-convolution. Primitive pseudo-remainder Sturm chain counts all distinct roots on (−∞,0). Bezoutian definiteness (all leading principal minors by Bareiss, sign orientation normalized) independently checks strict interlacing between h(t), h(qt) and h(q²t), and h_n/h_{n−1}, both endpoint scalings. This is a finite sanity check of exact hand theorems, not empirical extrapolation.
- 5 q values 1/5,1/2,2/3,4/5,9/10, n1..10, r1..6: 300 Sturm counts, 1950 coefficient equality checks (and r≥2 q-convolution identities checked within each). 500 strict q/q² mesh Bezout tests for width≥2. 45 negative controls r=1,n≥2 correctly fail strict q mesh because shared geometric roots.
- Gapped kernels: 7 (q,c) choices including c>1 but cq<1 (θ negative), n1..12: 714 q-difference coefficient identity checks, 84 negative-root counts, 168 strict q/q² mesh, 84 unscaled and 84 reciprocal endpoint interlacing checks. 77 coefficient mutation detections.
Output:
```json
{"formula":1950,"mesh":500,"st":300,"shiftEq":714,"kmesh":168,"kst":84,"inter":84,"endInter":84,"negative":45,"mutation":77}
```
Run as JavaScript function body: Function(code)() and inspect the returned object. All checks throw on failure. No huge computer certificate required; hand theorem relies on classical Jacobi and Lamprecht 2016.
```js

function ck(x,m){if(!x)throw Error(m)}
const abs=x=>x<0n?-x:x;
function gcd(a,b){a=abs(a);b=abs(b);while(b){let c=a%b;a=b;b=c}return a}
const F=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(!b)throw Error('zero denom');if(b<0n){a=-a;b=-b}let d=gcd(a,b);return [a/d,b/d]};
const add=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]), neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]),div=(a,b)=>F(a[0]*b[1],a[1]*b[0]),pow=(a,n)=>n<0?F(a[1]**BigInt(-n),a[0]**BigInt(-n)):F(a[0]**BigInt(n),a[1]**BigInt(n)),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];const one=F(1),zero=F(0);
function clear(a){let d=1n;for(let x of a)d=d/gcd(d,x[1])*x[1];return prim(a.map(x=>x[0]*(d/x[1])))}
function prim(a){a=a.slice();while(a.length&&a[a.length-1]===0n)a.pop();let d=0n;for(let x of a)d=gcd(d,x);return d?a.map(x=>x/d):a}
function scale(P,q){return clear(P.map((x,i)=>mul(F(x),pow(q,i))))}
function det(A){let a=A.map(x=>x.slice()),d=1n,s=1n,n=a.length;if(!n)return 1n;for(let k=0;k<n-1;k++){let p=k;while(p<n&&!a[p][k])p++;if(p===n)return 0n;if(p!==k){[a[k],a[p]]=[a[p],a[k]];s=-s}let w=a[k][k];for(let i=k+1;i<n;i++)for(let j=k+1;j<n;j++){let x=a[i][j]*w-a[i][k]*a[k][j];ck(x%d===0n,'bareiss exact');a[i][j]=x/d}for(let i=k+1;i<n;i++)a[i][k]=0n;d=w}return s*a[n-1][n-1]}
function bez(f,g){let n=Math.max(f.length,g.length)-1,A=Array.from({length:n},()=>Array(n).fill(0n));for(let i=1;i<=n;i++)for(let j=0;j<i;j++){let c=(f[i]||0n)*(g[j]||0n)-(f[j]||0n)*(g[i]||0n);for(let l=0;l<i-j;l++)A[i-1-l][j+l]+=c}return A}
function definite(f,g){let A=bez(f,g),sign=A[0][0]>0n?1n:-1n;if(!A[0][0])return false;for(let k=1;k<=A.length;k++){let d=det(A.slice(0,k).map(a=>a.slice(0,k)));if(d*sign**BigInt(k)<=0n)return false}return true}
function prem(a,b){let r=a.slice(),d=b.length-1,p=b[d];while(r.length>=b.length){let k=r.length-b.length,v=r[r.length-1]*(p<0n?-1n:1n);r=r.map(x=>x*abs(p));for(let i=0;i<b.length;i++)r[i+k]-=v*b[i];r=prim(r)}return r}
function sturm(P){let a=prim(P),b=prim(P.slice(1).map((x,i)=>x*BigInt(i+1))),s=[a,b];while(b.length){let r=prem(a,b).map(x=>-x);if(!r.length)break;s.push(r);a=b;b=r}return s}
const sign=x=>x<0n?-1:x>0n?1:0;
function variations(a){a=a.filter(x=>x);let v=0;for(let i=1;i<a.length;i++)if(a[i]!==a[i-1])v++;return v}
function negroots(P){let s=sturm(P);return variations(s.map(a=>sign(a.at(-1))*(a.length%2?1:-1)))-variations(s.map(a=>sign(a[0])))}
function elementary(alpha){let e=[1n];for(let x of alpha){e.push(0n);for(let j=e.length-1;j>=1;j--)e[j]+=x*e[j-1]}return e}
function schurRect(alpha,r){let e=elementary(alpha),n=alpha.length;return Array.from({length:n+1},(_,k)=>det(Array.from({length:r},(_,i)=>Array.from({length:r},(_,j)=>e[k-i+j]||0n))))}
function kernel(n,q,c){let K=[one];for(let k=1;k<=n;k++){let a=mul(pow(q,2*k-2),mul(sub(one,pow(q,n-k+1)),sub(one,mul(c,pow(q,n-k+1))))),b=mul(sub(one,pow(q,k)),sub(one,mul(c,pow(q,k))));K.push(mul(K[k-1],div(a,b)))}return K}
function d0(n,k,q){let p=one;for(let i=1;i<=k;i++)p=mul(p,div(sub(one,pow(q,n-k+i)),sub(one,pow(q,i))));return p}
function dj(n,k,j,q){let p=one;for(let i=1;i<=k;i++)p=mul(p,div(sub(one,pow(q,n+j-k+i)),sub(one,pow(q,j+i))));return p}
function hc(n,r,q){let arr=[];for(let k=0;k<=n;k++){let z=pow(q,r*k*(k-1)/2);for(let j=0;j<r;j++)z=mul(z,dj(n,k,j,q));arr.push(z)}return arr}
let formula=0,mesh=0,st=0,shiftEq=0,kmesh=0,kst=0,inter=0,endInter=0,negative=0,mutation=0;
for(let [a,b] of [[1n,5n],[1n,2n],[2n,3n],[4n,5n],[9n,10n]]){let q=F(a,b);for(let n=1;n<=10;n++){let alpha=Array.from({length:n},(_,i)=>a**BigInt(i)*b**BigInt(n-1-i));for(let r=1;r<=6;r++){let S=schurRect(alpha,r),H=hc(n,r,q);for(let k=0;k<=n;k++){let x=mul(H[k],F(b**BigInt(r*(n-1)*k)));ck(eq(x,F(S[k])),'hook vs dual JT');if(r>=2){let B=pow(q,k*(k-1)/2);B=mul(B,d0(n,k,q));let p=kernel(n,q,q)[k];for(let j=2;j<r;j++)p=div(mul(p,kernel(n,q,pow(q,j))[k]),B);ck(eq(p,H[k]),'q convolution');}formula++}
let P=clear(H);ck(negroots(P)===n,'negative simple roots');st++;if(r>=2){ck(definite(P,scale(P,q)),'strict q mesh');ck(definite(P,scale(P,pow(q,2))),'strict q2 mesh');mesh+=2}else if(n>=2){ck(!definite(P,scale(P,q)),'geometric equality control');negative++}}}}
for(let [q,c] of [[F(1,5),F(1,5)],[F(1,2),F(1)],[F(2,3),F(4,9)],[F(4,5),F(16,25)],[F(9,10),F(9,10)],[F(1,4),F(2)],[F(4,9),F(3,2)]])for(let n=1;n<=12;n++){
let K=kernel(n,q,c),P=clear(K),G=clear(kernel(n-1,q,c));for(let k=0;k<=n+1;k++){let x=k<=n?K[k]:zero,y=k?K[k-1]:zero;let v=mul(x,mul(sub(one,pow(q,k)),sub(one,mul(c,pow(q,k))))),w=k?mul(y,mul(sub(pow(q,k-1),pow(q,n)),sub(pow(q,k-1),mul(c,pow(q,n))))):zero;ck(eq(v,w),'q diff identity');shiftEq++;if(k===1&&n>1){ck(!eq(v,add(w,one)),'mutated identity');mutation++}}
ck(negroots(P)===n,'kernel simple negative roots');kst++;ck(definite(P,scale(P,q)),'kernel strict q');ck(definite(P,scale(P,pow(q,2))),'kernel strict q2');kmesh+=2;ck(definite(P,G),'unscaled interlacing');inter++;ck(definite(P,scale(G,pow(q,2))),'endpoint reciprocal interlacing');endInter++}
return {formula,mesh,st,shiftEq,kmesh,kst,inter,endInter,negative,mutation}

```
