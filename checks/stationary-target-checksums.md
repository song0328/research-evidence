# Optimal stationary target checksums for moving linear read snapshots

Scope: finite families of known linear read maps, a fixed linear target, transient read errors and erasures. Extra stored symbols are initialized before the snapshots and remain unchanged. This is not arbitrary hardware or repeated-read fault tolerance.

Let A be the target matrix, and B_i the measurement rows visible at snapshot i over a field F. The decoder must recover Ax from (B_i x,H(x)) at each single snapshot with at most t_i erroneous and e_i erased scalar readings, even in H(x). Let δ_i=2t_i+e_i. For each set E of at most δ_i original rows, define d_i(E)=rank([B_i without E;A])-rank(B_i without E). Define

    M = max({0} ∪ {d_i(E)+δ_i-|E| : d_i(E)>0}).

The optimal stationary bank has exactly M scalar rows over sufficiently large finite fields (also over infinite fields for linear storage). The lower bound holds for arbitrary finite-field stored functions. No efficient generic decoder or hardware timing guarantee is claimed.

## Proof

Two packets with different targets must have Hamming distance exceeding δ_i: erase up to e_i differences, then at most 2t_i remaining disagreements could otherwise be partitioned between the two faulty packets. This is also exactly target uniqueness after any δ_i punctures. Fix E. In a finite field of size Q the remaining original observations leave Q^d_i(E) possible target values. Puncture min(m,δ_i-|E|) of the m stored symbols additionally. If d_i(E)>0, surviving bank symbols must be at least d_i(E), establishing m≥d_i(E)+δ_i-|E|. For linear storage over an infinite field, replace the counting step by the same restricted-kernel rank inequality.

Conversely take m=M and choose every bank row as an unknown linear combination of the rows of A. For any fixed original and bank puncture sets totaling at most δ_i, at least d_i(E) bank rows remain whenever the deficit is positive. The row-space gap can be filled by a suitable assignment for these rows; a full-rank minor is therefore a nonzero polynomial in the bank coefficients. The product over all finite puncture choices is nonzero. Over an infinite field it has a nonzero value; over a finite field it does so when Q exceeds its total degree. At that assignment, every punctured observed row span contains row(A), giving one common stationary bank and exact target recovery. Small fields may require explicit construction.

For a fixed one-final-write linear transform, visible rows at cut S are the completed output rows and the remaining original-coordinate rows. Let K=max_S(rank(A[:,S])-rank(A[S,S])). If A≠0 and every cut, including the initial cut, must recover every remaining target from one noisy snapshot, the same proof gives exactly K+δ extra symbols for constant δ. For upper bound, erasing |E| rows raises the deficit by at most |E|. For K>0 use a maximizing cut for the lower bound; completed target rows are already observed, so the deficit is entirely in the remaining targets. For K=0 and δ>0, puncture one influential input at the initial cut, then use the general lower bound. Free later rereads invalidate this lower-bound argument.

## Independently executable concrete control

Use a permutation of four coordinates consisting of two swaps. If any order of final writes is permitted, K=2; with one arbitrary read error δ=2, the optimal bank is four symbols. Use a Cauchy matrix over GF(101), whose square minors are nonsingular. Code checks all 16 cuts and every set of up to two punctures on the actual eight-row observations. It also deliberately removes one extra symbol and finds all three failures obtained by puncturing two of the remaining three bank rows at the maximum-deficit cut.

```javascript
const q=101,n=4,m=4,delta=2;
const mod=x=>(x%q+q)%q;
function inv(x){for(let k=1;k<q;k++)if(mod(x*k)===1)return k;throw Error('zero denominator');}
function rank(rows){
 let A=rows.map(r=>r.map(mod)),r=0;
 for(let j=0;j<n;j++){
  let i=A.findIndex((a,i)=>i>=r&&a[j]!==0);
  if(i<0)continue;[A[r],A[i]]=[A[i],A[r]];
  let h=inv(A[r][j]);A[r]=A[r].map(x=>mod(x*h));
  for(let k=r+1;k<A.length;k++){h=A[k][j];A[k]=A[k].map((x,s)=>mod(x-h*A[r][s]));}
  r++;
 }
 return r;
}
const units=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>+(i===j)));
const pi=[1,0,3,2],H=Array.from({length:m},(_,i)=>Array.from({length:n},(_,j)=>inv(i-(10+j))));
let checks=0,negative=0;
for(let S=0;S<(1<<n);S++){
 const B=units.map((u,i)=>S>>i&1?units[pi[i]]:u).concat(H);
 for(let e=0;e<(1<<(n+m));e++){
  let k=0;for(let a=e;a;a&=a-1)k++;if(k>delta)continue;
  if(rank(B.filter((_,i)=>!(e>>i&1)))!==n)throw Error('punctured rank');
  checks++;
 }
}
// A one-short bank cannot pass at cut S={0,2}, both coordinates missing.
const C=units.map((u,i)=>5>>i&1?units[pi[i]]:u).concat(H.slice(0,3));
for(let i=4;i<7;i++)for(let j=i+1;j<7;j++)if(rank(C.filter((_,k)=>k!==i&&k!==j))<n)negative++;
if(checks!==592||negative!==3)throw Error('control');
console.log(JSON.stringify({positivePunctures:checks,oneShortFailures:negative}));
```

Verified output: 592 positive punctures, 3 one-short failures. No real hardware was modified or measured.

## Prior work and boundaries

- Huang and Abraham, [Algorithm-Based Fault Tolerance for Matrix Operations](https://doi.org/10.1109/TC.1984.1676475), 1984. Classical checksum matrices and matrix operations.
- Jou and Abraham, [Fault-tolerant matrix operations ... using weighted checksums](https://doi.org/10.1117/12.944013), 1984.
- Classical coding distance/puncturing, Cauchy matrices, and linear row-span recovery.

The exact finite family target-only bank formula and one-snapshot cut specialization are the scoped contribution in this note. No historical priority, original Cauchy construction, new hardware mechanism, or general ABFT performance claim is made. AI-assisted derivation and separate computational check.
