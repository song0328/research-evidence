# Exact sharp universal L1 distortion of finite symmetric diversities

## Results

A finite symmetric diversity assigns a value \(f(|A|-1)\) to each nonempty subset \(A\), where the cardinality function \(f\) is nondecreasing, subadditive, zero at zero and strictly positive elsewhere. Let \(D_{\rm sym}\) be the supremum of the optimal \(L_1\) distortion over finite symmetric diversities.

- For the concave subclass, the sharp uniform constant is
\[
C=(1-e^{-1/2})^{-1}\approx2.541494.
\]
- For the whole symmetric class, the exact sharp uniform supremum is
\[
D_{\rm sym}=2(1+\ln 2)\approx 3.38629436111989.
\]
The following derivation includes intermediate lower bounds and the final unit-plateau construction which matches the upper.
- A finite explicitly defined nonconcave family also has distortion at least the exact rational \(3250/1171>C\) for one formal finite cardinality.

The exact general symmetric supremum is resolved. The question for arbitrary (nonsymmetric) diversities remains unresolved; no claim is made that a single finite instance attains the supremum, nor any dimension or polynomial-size embedding assertion.

**Primary source.** D. Bryant and P. F. Tupper, *Constant Distortion Embeddings of Symmetric Diversities*, Analysis and Geometry in Metric Spaces 4 (2016), [arXiv:1604.01863v2](https://arxiv.org/html/1604.01863v2), DOI 10.1515/agms-2016-0016, Propositions 2, 8, 9 and Theorems 7, 11. The source establishes the cardinality characterization, cut-cone representation, cap mixture and qualitative constant distortion. The source [general open problem](https://arxiv.org/abs/1712.01960) and the [algorithmic limited-query obstruction](https://arxiv.org/abs/2303.04199) are distinct. This result is independently reviewed; historical priority and peer review are not certified.

## 1. Sharp concave constant

For cap \(i\) set \(\psi_i(k)=\min(i,k)\). A deterministic nonnegative combination of all physical indicator cuts with independent inclusion probability \(p\) yields
\[
h(k)=1-p^{k+1}-(1-p)^{k+1}.
\]
Take \(p=1/(2i)\). This function is increasing and concave with \(h(0)=0,\ h(1)\le1/i\). Hence
\[
\frac{h(i)}i\psi_i(k)\le h(k)\le\frac1i\psi_i(k)
\]
for every integer \(k\). For \(i=1,2\), the corner values are \(1/2,9/16\). For \(i\ge3\), \((1-p)^{i+1}\le e^{-1/2}e^{-1/(2i)}\) and \(p^{i+1}<1/(4i+2)<e^{-1/2}(1-e^{-1/(2i)})\). Thus \(h(i)\ge1-e^{-1/2}\), tending to equality; scaling gives the upper bound \(C\).

For a matching lower bound, let \(n=i^3\) and symmetrize any split embedding normalized to \(\psi_i\le g\le D\psi_i\). Denote total weights of cuts of size \(\ell\) by \(\lambda_\ell\ge0\) for \(1\le\ell\le\lfloor n/2\rfloor\), folding complementary sizes. Define
\[
c_\ell(k)=1-\frac{\binom{\ell}{k+1}+\binom{n-\ell}{k+1}}{\binom n{k+1}},\quad
a_\ell=c_\ell(1)=\frac{2\ell(n-\ell)}{n(n-1)}.
\]
Then \(\sum\lambda_\ell=W=g(n-1)\le Di,\ \sum a_\ell\lambda_\ell=g(1)\le D\). Write \(p=\ell/n\le1/2,\ q=1-p\). Coupling independent draws with draws conditional on distinctness gives error at most \(\binom{i+1}{2}/n=o(1)\). Hence \(c_\ell(i)\le1-q^{i+1}+o(1)\). Uniformly \(q^{i+1}\ge e^{-ia_\ell/2}-o(1)\): on \(p\le i^{-2/3}\), the two logarithmic exponents differ by at most \(p+(2i+1)p^2+i/(n-1)=o(1)\); otherwise \(e^{-ia_\ell/2}\le e^{-i^{1/3}/2}\). Tangency of \(1-e^{-ia/2}\) at \(a=1/i\) gives
\[
c_\ell(i)\le 1-\tfrac32 e^{-1/2}+\tfrac i2 e^{-1/2}a_\ell+o(1).
\]
Both coefficients nonnegative; uniform error allows summing over all cuts. It follows that \(i\le g(i)\le Di(1-e^{-1/2}+o(1))\). The cap family approaches \(C\), and every nondecreasing concave cardinal function is a nonnegative mixture of caps, by its decreasing slopes. Combining the cap embeddings proves the exact concave-class supremum.

### Exact finite cap reduction

Every generator \(c_\ell\) is increasing concave: its successive increments count the probability that all previous distinct samples occupy one side and the next hits the other. The two contributions decrease by ratios \((\ell-k-1)/(n-k-2)\) and \((n-\ell-k-1)/(n-k-2)\), with zero after impossible events. Thus for any mixture \(g\), ratio \(g(k)/\psi_i(k)\) has minimum at \(i\) and maximum at one endpoint \(1,n-1\). The exact optimal distortion equals \(i/M\), where \(M\) is the maximum of \(\sum\lambda_\ell c_\ell(i)\) under \(\sum\lambda_\ell\le i,\sum a_\ell\lambda_\ell\le1,\lambda_\ell\ge0\). The bounded linear program has an optimal vertex with at most two positive weights. Single-support candidates use \(\lambda=\min(i,1/a_\ell)\); double-support candidates use both capacities tight with \(\lambda_2=(1-i a_1)/(a_2-a_1)\), \(\lambda_1=i-\lambda_2\), for \(a_1\le1/i\le a_2\). This is an exact rational finite algorithm for caps, not for arbitrary nonconcave functions.

## 2. Improved universal upper for symmetric diversities

Let \(g\) be the least concave majorant of the finite cardinal function \(f\), extended linearly between integers and constantly after \(n-1\). For fixed integer \(k\ge1\), subadditivity and monotonicity imply \(f(b)\le\lceil b/k\rceil f(k)\le(1+(b-1)/k)f(k)\) for every integer \(b\ge1\). The affine line is also nonnegative at zero. Thus \(g(x)\le(1+(x-1)/k)f(k)\) for real \(x\ge0\). Write \(g=\sum\beta_i\psi_i\) with nonnegative coefficients, using slope differences.

Put \(a=\ln2\). For \(i\ge2\) take Bernoulli split probability \(p=a/i\) and total weight \(i\), yielding \(h_i(k)=i(1-p^{k+1}-(1-p)^{k+1})\). A cut must hit the smaller side, so \(h_i(k)\le\min(i,a(k+1))\). At \(k=i\), \((1-p)^{i+1}\le\frac12 e^{-a/i}\) and \(p^{i+1}\le(a/i)^3\le a/[2(i+a)]\le\frac12(1-e^{-a/i})\). By concavity and monotonicity, \(h_i(k)\ge\psi_i(k)/2\). For \(i=1\) use balanced cuts \(h_1(k)=1-2^{-k}\), satisfying the same bounds for integer \(k\ge1\). Thus the actual combined cut function \(H=\sum\beta_i h_i\) satisfies
\[
f(k)/2\le H(k)\le g(a(k+1))\le (1+a+(a-1)/k)f(k)\le(1+a)f(k).
\]
Scaling by two proves \(D_{\rm sym}\le2(1+\ln2)\).

## 3. Hierarchical lower on the whole physical cut cone

Fix integer \(L\ge1\), then integer \(m\to\infty\). Set \(Q=m^{2L+2}\), \(A=Q^2\), \(c_j=m^{j+1}\), \(k_0=m,\ t_j=A k_j,\ k_{j+1}=m t_j\) for \(j<L\). Let \(n=k_L^3+1\). Define \(f(s)\) as the minimum cover cost of \(s\) units using unit objects (cost1) or unlimited objects of capacity \(t_j\), cost \(c_j\) for \(j<L\), capped at \(c_L\). Excess coverage is allowed. Combining covers proves subadditivity and increasing demand proves monotonicity; the cap preserves both, and nonzero demand costs positive. This is an actual finite symmetric diversity.

The exact costs are \(f(1)=1,\ f(k_j)=c_j,\ f(t_j)=c_j,\ f(n-1)=c_L\). For \(k_j\) with \(j\ge1\), \(m\) previous blocks achieve \(c_j\); all smaller types have cost/capacity at least \(c_{j-1}/t_{j-1}\), whereas any larger block costs at least \(c_j\). At \(t_j\), one type-j block suffices and monotonicity gives the reverse inequality. For \(k_0\), units suffice; no smaller-cost large block exists.

Normalize \(f\le g\le Df\) and symmetrize all physical split weights as before. Now total mass \(W\le D c_L\); pair cost \(\sum a_\ell\lambda_\ell\le D\). Write \(\eta=m^{-1/2},\theta_j=1/(Q k_j)\). Disjoint bands \(B_0:p\ge\theta_0\), \(B_j:\theta_j\le p\le\eta/t_{j-1}\) for \(1\le j<L\), and terminal \(B_L:p\le\eta/t_{L-1}\) separate the relevant scales. They are disjoint because \(\theta_j\le\eta/t_{j-1}<\theta_{j-1}\). Write \(g_j,W_j\) for the contribution and total mass in band j, \(u_j=g_j(t_{j-1})/c_{j-1}\) for \(1\le j\le L\).

All limits below first hold with **fixed L**. At \(k_j\), cuts with \(p>\eta/t_{j-1}\) (if \(j\ge1\)) have \(c_\ell(t_{j-1})\ge1-e^{-\eta}-2^{-t_{j-1}}\ge\eta/3\) eventually, by without-replacement bounds. Their total weight, hence ramp contribution, is at most \(3D c_{j-1}/\eta=o(c_j)\). For \(j<L\), cuts below \(\theta_j\) contribute at most \(W(k_j+1)\theta_j\le2D c_L/Q=o(c_j)\) by the union bound. This accounts for the omitted intermediate cut sizes as well. Therefore \(g_j(k_j)\ge(1-o(1))c_j\). At \(t_j\) band j saturates since \(\theta_jt_j=Q\to\infty\), and distinct band j+1 contributes exactly \(u_{j+1}c_j\). Thus
\[
 W_j/c_j\le(D-u_{j+1})/(1-o(1)).
\]
The terminal condition is \(u_L\ge1-o(1)\) by concavity and \(k_L=m t_{L-1}\).

For \(1\le j<L\) let \(t=t_{j-1},k=k_j=mt\). Band j obeys \(p t\le\eta\). Two-term Bonferroni and without-replacement monotonicity give
\[
 c_\ell(t)/(pt)\ge 1-\eta(1+1/t)/2-1/t,
\]
uniformly even for very small \(p>0\). Hence \(\sum_{B_j}\lambda_\ell p t\le(1+o(1))u_j c_{j-1}\). At \(k\), conditioning independent draws on distinctness incurs collision probability \(O(k_L^2/n)=o(1)\); the difference between \((k+1)\ln(1-p)\) and \(-kp\) is bounded by \(p+(k+1)p^2=o(1)\) since \(m\eta^2=1\). Thus \(c_\ell(k)\le1-e^{-kp}+o(1)\) uniformly. Jensen and monotonicity of the perspective \(W(1-e^{-K/W})\) in both nonnegative resources W,K yield, after dividing by \(c_j\),
\[
1-o(1)\le w_j(1-e^{-(1+o(1))u_j/w_j})+o(1),\quad w_j=(D-u_{j+1})/(1-o(1)).
\]
The first ramp uses the earlier uniform cap inequality and pair budget \(\sum a_\ell\lambda_\ell\le D\), giving
\[
 1-o(1)\le w_0(1-e^{-D/(2w_0)})+o(1),\quad w_0=(D-u_1)/(1-o(1)).
\]
All errors vanish uniformly, since plateau controls \(W_j=O(Dc_j)\). The perspective extends continuously to W=0 by zero.

For fixed L, pass to a convergent subsequence of \((u_1,\ldots,u_L)\) in the compact cube \([0,D]^L\). The exact necessary inequalities become \(u_L\ge1\),
\[
 u_j\ge\Phi(D-u_{j+1}),\qquad
 1\le(D-u_1)(1-e^{-D/[2(D-u_1)]}),
 \quad \Phi(w)=-w\ln(1-1/w)\quad(w>1).
\]
Every denominator exceeds one because its corresponding right-side perspective must reach one.

Suppose uniform D works for every finite L. Let \(v_0=1,\ v_{r+1}=\Phi(D-v_r)\). Since \(\Phi\) decreases and is strictly greater than one, the iterates increase. Fixed-L feasibility gives \(v_{L-1}\le u_1\); the initial inequality uniformly forces \(D-u_1\ge w_{\min}>1\) for fixed D, because its right side at w=1 is below one. Thus the iterates are uniformly bounded and converge to \(v=\Phi(w),\ w=D-v>1\), with the initial inequality still holding. Since \(e^{-v/w}=1-1/w\), the initial inequality implies \(D\ge2v\), or \(w\ge v\). Consequently \(w\ge c=(1-e^{-1})^{-1}\). The function \(w+\Phi(w)\) is increasing for \(w\ge c\): derivative at c is \(3-e>0\), second derivative \(1/[w(w-1)^2]>0\). Therefore \(D\ge2c\), as claimed. The initial **pair** resource is essential; minimizing the unconstrained fixed point alone yields a weaker result. This argument takes the large m limit at each fixed L before the number of scales increases. It does not assert a particular finite n has the limit constant.

## 4. Exact finite lower distinct from concave optimum

For integer i, t=i³, b=⌊√i⌋, n=i⁵, use the capped cost \(f(k)=\min(bi,i\lfloor k/t\rfloor+\min(i,k\bmod t))\). This is the cover cost with units and one block type. It has \(f(i)=f(t)=i,\ f(bt)=f(n-1)=bi,\ f(1)=1\). Use fast \(p\ge1/i^2\) and slow cuts. Uniform cap estimate can be made explicit: \(c_\ell(i)\le1-e^{-ia_\ell/2}+12/i\). Indeed \(x=ia_\ell/2\ge ip/2,\ y=-(i+1)\ln(1-p)\) satisfy \(y-x\le p+(2i+1)p^2\). If positive, the difference of exponentials is bounded by \(e^{-ip/2}[p+(2i+1)p^2]\le11/i\), using \(u e^{-u}<1/2,\ u^2e^{-u}<1\) for \(u=ip/2\); otherwise it is nonpositive. The collision adds at most \(1/i\).

At i=100000, b=316, tangent at \(3/4\) and rational \(47/100<e^{-3/4}<48/100\) give \(c_\ell(i)\le9/50+(6i/25)a_\ell\). Fast cuts satisfy \(c_\ell(t)-c_\ell(bt)/b\ge 99/100\) by saturation, slow cuts have \(c_\ell(i)\le S=(i+1)/i^2\) and nonnegative difference by concavity. Thus for every physical size generator
\[
c_\ell(i)\le \frac2{11}\left(c_\ell(t)-\frac{c_\ell(bt)}b\right)+\frac{6i}{25}a_\ell+S.
\]
Sum against nonnegative cut weights, use \(g(i)\ge i,\ g(t)\le Di,\ g(bt)\ge bi,\ g(1)\le D,\ W\le Dbi\), and \(Sb<1/250\). This gives \(D\ge3250/1171>8/3>C\). This actual finite diversity has formally n=10²⁵ points; no finite enumeration is asserted.

## 5. Exact lower: the unit initial plateau

Repeat the hierarchical construction in §3, but fix the first ramp at \(k_0=c_0=1\) rather than choosing a growing initial cap. Use \(c_j=m^j\), retaining \(Q,A,t_j,k_{j+1},n\) as defined there. The same actual cover-cost function is positive, nondecreasing and subadditive. Now \(f(1)=f(t_0)=1\), and all other exact ramp and plateau values are \(c_j\) by the same cost-per-capacity argument. It is nonconcave since one initial block covers \(t_0\) units at cost one, but \(t_0+1\) costs two when \(m\ge2\).

Every intermediate ramp, band separation, plateau budget and uniform error from §3 applies unchanged: with fixed L, \(c_L/c_j=m^{L-j}\) and \(k_0=1\) gives the omitted initial small-p contribution at most \(2D c_L/Q=o(1)\). Thus \(g_0(1)\ge1-o(1)\). Now the exact physical pair-cut probability has the universal maximum
\[
 a_\ell=\frac{2\ell(n-\ell)}{n(n-1)}\le\frac n{2(n-1)}.
\]
Consequently \(W_0\ge2-o(1)\). The plateau \(t_0\) budget still subtracts the next disjoint band's contribution, yielding \(W_0\le(D-u_1)/(1-o(1))\). Instead of the intermediate initial Jensen constraint of §3 we now obtain \(D-u_1\ge2-o(1)\).

For fixed L first let m tend to infinity. The exact limiting constraints are
\[
u_L\ge1,\quad u_j\ge\Phi(D-u_{j+1}),\quad D-u_1\ge2,
\qquad \Phi(w)=-w\ln(1-1/w),\ w>1 .
\]
If every finite symmetric diversity had distortion at most \(D<2+2\ln2\), these conditions would be feasible for every fixed L. As before \(v_0=1,\ v_{r+1}=\Phi(D-v_r)\) are increasing and bounded above by \(D-2\) by finite-L backward induction. The limit \(v=\Phi(w)\) satisfies \(w=D-v\ge2\). On \(w\ge2\), \(w+\Phi(w)\) increases strictly: derivative at two is \(\ln2\), second derivative \(1/[w(w-1)^2]>0\). Therefore \(D=w+\Phi(w)\ge2+2\ln2\), a contradiction.

This proves the exact matching lower for the full symmetric class. The finite hierarchy length is held fixed during the large-m limit, and only then allowed to grow; no uniformity in an infinite scale count is assumed. No concrete finite m threshold is inferred from the finite-L recurrence certificates.

## Verification

Independent exact checkers below cover finite cap optima, shifted upper and finite dual constants, and fixed-L hierarchical recurrence contradictions with rational log and exp truncations. In particular D=3.163 is excluded already with L=13 in the fixed-L large-m limit. The analytic proofs give the universal results, not the finite tests alone.

### Exact finite cap optimization
```js
function audit(){
 const gcd=(a,b)=>{a=a<0n?-a:a;while(b){[a,b]=[b,a%b]}return a||1n};
 const R=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b};let g=gcd(a,b);return [a/g,b/g]};
 const add=(x,y)=>R(x[0]*y[1]+y[0]*x[1],x[1]*y[1]),sub=(x,y)=>R(x[0]*y[1]-y[0]*x[1],x[1]*y[1]),mul=(x,y)=>R(x[0]*y[0],x[1]*y[1]),div=(x,y)=>R(x[0]*y[1],x[1]*y[0]),cmp=(x,y)=>{let z=x[0]*y[1]-y[0]*x[1];return z<0n?-1:z>0n?1:0},min=(x,y)=>cmp(x,y)<0?x:y;
 function choose(n,k){if(k<0||k>n)return 0n;let x=1n;for(let j=1;j<=k;j++)x=x*BigInt(n-j+1)/BigInt(j);return x}
 function c(n,l,k){let d=choose(n,k+1);return R(d-choose(n-l,k+1)-choose(l,k+1),d)}
 function bern(i,k){let b=BigInt(2*i);return R(b**BigInt(k+1)-1n-(b-1n)**BigInt(k+1),b**BigInt(k+1))}
 let opts=0,single=0,pair=0,gen=0,full=0,examples=[],max={};
 for(let n=2;n<=30;n++)for(let i=1;i<n;i++){let t=R(i),budget=R(1),a=Array.from({length:Math.floor(n/2)},(_,j)=>c(n,j+1,1)),cor=a.map((_,j)=>c(n,j+1,i)),best=R(0),w=null;
 for(let j=0;j<a.length;j++){let x=min(t,div(budget,a[j]));let score=mul(x,cor[j]);if(cmp(score,best)>0){best=score;w=[[j,x]]}single++}
 for(let j=0;j<a.length;j++)for(let k=j+1;k<a.length;k++){if(cmp(mul(t,a[j]),budget)>0||cmp(mul(t,a[k]),budget)<0)continue;let y=div(sub(budget,mul(t,a[j])),sub(a[k],a[j])),x=sub(t,y),score=add(mul(x,cor[j]),mul(y,cor[k]));if(cmp(score,best)>0){best=score;w=[[j,x],[k,y]]}pair++}
 let D=div(t,best);if(cmp(D,div(R(1),bern(i,i)))>0)throw Error("upper");
 let sum=R(0),edge=R(0);for(let [j,x] of w){sum=add(sum,x);edge=add(edge,mul(x,a[j]))}if(cmp(sum,t)>0||cmp(edge,budget)>0)throw Error("bad mass");
 for(let k=1;k<n;k++){let val=R(0);for(let [j,x] of w)val=add(val,mul(x,c(n,j+1,k)));let scaled=mul(D,val),psi=R(Math.min(i,k));if(cmp(scaled,psi)<0||cmp(scaled,mul(D,psi))>0)throw Error("full");full++}
 if(n===4||n===30&&[1,3,4,7,12,29].includes(i))examples.push([n,i,D.map(String),w.map(([j,x])=>[j+1,x.map(String)])]);opts++;
 }
 for(let n=2;n<=10;n++)for(let k=1;k<n;k++)for(let l=1;l<n;l++){let cnt=0,yes=0;const mask=(1<<(k+1))-1;for(let s=0;s<1<<n;s++){let b=0;for(let j=0;j<n;j++)b+=(s>>j)&1;if(b!==l)continue;cnt++;if((s&mask)!==0&&(s&mask)!==mask)yes++}if(cmp(c(n,l,k),R(yes,cnt)))throw Error("literal");gen++}
 return {opts,single,pair,full,gen,examples}
}
console.log(JSON.stringify(audit()));
```

### Shifted upper and finite certificate
```js
function generalAudit(){
 const G=(a,b)=>{a=a<0n?-a:a;while(b){[a,b]=[b,a%b]}return a||1n};const F=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}let d=G(a,b);return[a/d,b/d]};
 const add=(x,y)=>F(x[0]*y[1]+y[0]*x[1],x[1]*y[1]),sub=(x,y)=>F(x[0]*y[1]-y[0]*x[1],x[1]*y[1]),mul=(x,y)=>F(x[0]*y[0],x[1]*y[1]),div=(x,y)=>F(x[0]*y[1],x[1]*y[0]),cmp=(x,y)=>x[0]*y[1]-y[0]*x[1],ok=x=>{if(!x)throw Error("inequality")};
 function ch(n,k){if(k>n||k<0)return 0n;let x=1n;for(let j=1;j<=k;j++)x=x*BigInt(n-j+1)/BigInt(j);return x}
 function c(n,l,k){let den=ch(n,k+1);return F(den-ch(l,k+1)-ch(n-l,k+1),den)}
 let family=0,gen=0,hull=0,upper=0;for(let i=2;i<=16;i++)for(let b=2;b<=4;b++){let t=i*i+1,n=b*t+2,f=Array.from({length:n},(_,k)=>Math.min(b*i, i*Math.floor(k/t)+Math.min(i,k%t)));for(let k=0;k<n;k++){let costs=[];for(let j=0;j<=Math.ceil(k/t)+1;j++)costs.push(j*i+Math.max(0,k-j*t));ok(f[k]===Math.min(b*i,...costs));if(k)ok(f[k]>=f[k-1]);family++;for(let l=0;k+l<n;l++){ok(f[k+l]<=f[k]+f[l]);family++}}for(let l=1;l<=Math.floor(n/2);l++){ok(cmp(mul(F(b),c(n,l,t)),c(n,l,b*t))>=0n);gen++}}
 // Independent direct affine-envelope evaluation as maximum of all two-point chords; verify h_i shift using rational a=7/10.
 for(let n=2;n<=10;n++){function rec(f){if(f.length===n+1){let g=f.map((v,k)=>{let best=F(v);for(let a=0;a<=k;a++)for(let b=k;b<=n;b++)if(a<b){let cv=F(f[a]*(b-k)+f[b]*(k-a),b-a);if(cmp(cv,best)>0n)best=cv}return best});for(let k=1;k<=n;k++){let s=F(0);for(let j=1;j<=n;j++){let beta=j===n?sub(g[j],g[j-1]):sub(mul(F(2),g[j]),add(g[j-1],g[j+1]));ok(beta[0]>=0n);let h=j===1?F(2n**BigInt(k)-1n,2n**BigInt(k)):F(BigInt(j)*((10n*BigInt(j))**BigInt(k+1)-7n**BigInt(k+1)-(10n*BigInt(j)-7n)**BigInt(k+1)),(10n*BigInt(j))**BigInt(k+1));s=add(s,mul(beta,h))}ok(cmp(s,F(f[k],2))>=0n&&cmp(s,F(17*f[k],10))<=0n);upper++}hull++;return}let k=f.length;for(let v=f[k-1];v<=k;v++){if(k===1&&v!==1)continue;if(f.every((a,j)=>j===0||v<=a+f[k-j]))rec([...f,v])}}rec([0])}
 // Exact alternating Taylor and certified finite parameters.
 let term=F(1),sum=F(1),T4,T5;for(let j=1;j<=5;j++){term=mul(term,F(-3,4*j));sum=add(sum,term);if(j===4)T4=sum;if(j===5)T5=sum}
 const i=100000n,b=316n,S=F(i+1n,i*i),gamma=sub(sub(F(1),F(2,i)),F(1,b));
 ok(cmp(T5,F(47,100))>0n&&cmp(T4,F(48,100))<0n&&cmp(gamma,F(99,100))>0n&&cmp(mul(S,F(b)),F(1,250))<0n);
 const A=F(2,11),B=F(6,25),L=div(add(F(1),A),add(add(A,B),F(1,250)));ok(cmp(L,F(3250,1171))===0n&&cmp(L,F(8,3))>0n);
 return {family,gen,hull,upper,T4:T4.map(String),T5:T5.map(String),gamma:gamma.map(String),L:L.map(String)}
}
console.log(JSON.stringify(generalAudit()));
```

### Hierarchical fixed-scale tests
```js
function independent(){
const gcd=(a,b)=>{a=a<0n?-a:a;while(b){[a,b]=[b,a%b]}return a||1n};const R=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}let g=gcd(a,b);return[a/g,b/g]};
const add=(x,y)=>R(x[0]*y[1]+y[0]*x[1],x[1]*y[1]),sub=(x,y)=>R(x[0]*y[1]-y[0]*x[1],x[1]*y[1]),mul=(x,y)=>R(x[0]*y[0],x[1]*y[1]),div=(x,y)=>R(x[0]*y[1],x[1]*y[0]),cmp=(x,y)=>x[0]*y[1]-y[0]*x[1],assert=x=>{if(!x)throw Error("check")};
function bound(D,L){let v=R(1),grid=10000000n;for(let j=1;j<L;j++){let w=sub(D,v);assert(cmp(w,R(1))>0n);let s=R(0),q=R(1);for(let a=1;a<=50;a++){s=add(s,div(q,R(a)));q=div(q,w)}v=R(s[0]*grid/s[1],grid)}let w=sub(D,v),x=div(D,mul(R(2),w));let s=R(1),term=R(1);for(let j=1;j<=15;j++){term=div(mul(term,R(-x[0],x[1])),R(j));s=add(s,term)}let rhs=mul(w,sub(R(1),s));assert(cmp(rhs,R(1))<0n);return [D.map(String),L,v.map(String),String(rhs[0]*1000000000n/rhs[1])]}
let intervals=0,scale=0,toy=0;
for(let L=1;L<=12;L++)for(let m of [4n,9n,25n]){let Q=m**BigInt(2*L+2),A=Q*Q,k=m,prev=1n,eta=R(1n,BigInt(Math.sqrt(Number(m))));for(let j=0;j<L;j++){let t=A*k,theta=R(1,k*Q);assert(cmp(mul(theta,R(k)),R(1,Q))===0n&&cmp(mul(theta,R(t)),R(Q))===0n);if(j){let upper=div(eta,R(prev));assert(cmp(theta,upper)<0n&&cmp(upper,R(Q,prev))<0n);intervals++}prev=t;k=m*t;scale++}}
for(const [m,A,L] of [[2,3,2],[3,5,2],[2,2,3]]){let k=[m],t=[],c=[];for(let j=0;j<=L;j++){c.push(m**(j+1));if(j<L){t.push(k[j]*A);k.push(m*t[j])}}let n=k[L]+2;let f=Array(n+1).fill(Infinity);f[0]=0;for(let s=1;s<=n;s++){f[s]=Math.min(c[L],1+f[s-1]);for(let j=0;j<L;j++)f[s]=Math.min(f[s],c[j]+f[Math.max(0,s-t[j])]);}for(let j=0;j<=L;j++){assert(f[k[j]]===c[j]);if(j<L)assert(f[t[j]]===c[j]);}for(let x=0;x<=n;x++)for(let y=0;x+y<=n;y++){assert(f[x+y]<=f[x]+f[y]);toy++}}
return {intervals,scale,toy,certificates:[[3,1,2],[31,10,3],[63,20,6],[79,25,9],[3163,1000,13]].map(([a,b,L])=>bound(R(a,b),L))}
}
console.log(JSON.stringify(independent()));
```

### Exact unit-plateau endpoint and finite-scale certificates
```js
function endpointAudit(){
 const gcd=(a,b)=>{a=a<0n?-a:a;while(b){[a,b]=[b,a%b]}return a||1n};const R=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}let g=gcd(a,b);return[a/g,b/g]};
 const add=(x,y)=>R(x[0]*y[1]+y[0]*x[1],x[1]*y[1]),sub=(x,y)=>R(x[0]*y[1]-y[0]*x[1],x[1]*y[1]),mul=(x,y)=>R(x[0]*y[0],x[1]*y[1]),div=(x,y)=>R(x[0]*y[1],x[1]*y[0]),cmp=(x,y)=>x[0]*y[1]-y[0]*x[1],ok=x=>{if(!x)throw Error("check")};
 function test(d,L){let v=R(1),grid=100000000n;for(let j=1;j<L;j++){let w=sub(d,v);ok(cmp(w,R(1))>0n);let q=R(1),s=R(0);for(let a=1;a<=60;a++){s=add(s,div(q,R(a)));q=div(q,w)}v=R(s[0]*grid/s[1],grid)}let w=sub(d,v);ok(cmp(w,R(2))<0n);return [d.map(String),L,v.map(String),w.map(String)]}
 let identities=0,pairs=0,cost=0;
 for(let L=1;L<=12;L++)for(const m of [4n,9n,25n]){let Q=m**BigInt(2*L+2),t=Q*Q,k=1n,c=1n,prev=1n,eta=R(1n,BigInt(Math.sqrt(Number(m))));for(let j=0;j<L;j++){let theta=R(1,k*Q);ok(cmp(mul(theta,R(k)),R(1,Q))===0n);ok(cmp(mul(theta,R(t)),R(Q))===0n);if(j){let hi=div(eta,R(prev));ok(cmp(theta,hi)<0n&&cmp(hi,R(Q,prev))<0n)}ok(c===m**BigInt(j));prev=t;k=m*t;t=k*Q*Q;c*=m;identities++}}
 for(let n=2;n<=200;n++)for(let l=1;l<=n/2;l++){ok(4*l*(n-l)<=n*n);pairs++}
 for(const [m,A,L] of [[2,3,2],[2,2,3],[3,4,2]]){let k=[1],t=[],c=[];for(let j=0;j<=L;j++){c.push(m**j);if(j<L){t.push(k[j]*A);k.push(m*t[j])}}let n=k[L]+4, f=[0];for(let s=1;s<=n;s++){let z=Math.min(c[L],1+f[s-1]);for(let j=0;j<L;j++)z=Math.min(z,c[j]+f[Math.max(0,s-t[j])]);f.push(z)}for(let j=0;j<=L;j++){ok(f[k[j]]===c[j]);if(j<L)ok(f[t[j]]===c[j])}for(let x=0;x<=n;x++)for(let y=0;x+y<=n;y++){ok(f[x+y]<=f[x]+f[y]);cost++}}
 return {identities,pairs,cost,cert:[[3,1,2],[33,10,2],[337,100,4],[677,200,6],[16931,5000,8]].map(([a,b,L])=>test(R(a,b),L))}
}
console.log(JSON.stringify(endpointAudit()));
```
The independent endpoint checker validates 234 scale identities, 10000 pair-generator inequalities, 14451 toy cost constraints and exact rational finite-L contradictions. In particular D=3.3862 is excluded with L=8 in the fixed-L large-m limit.
