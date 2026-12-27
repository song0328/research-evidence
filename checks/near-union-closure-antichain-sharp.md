# Near-union-closure with all points rare: sharp antichain deletion and near-full regime

## Source and exact scope
Fabius Wiesner, MathOverflow 514661, "Optimal asymptotic order," Aug 25, 2026, https://mathoverflow.net/questions/514661/optimal-asymptotic-order. A finite family F of n distinct sets has bad-pair count ebar(F)=#{unordered distinct A,B∈F : A∪B∉F}, and every point of its union is assumed to appear in strictly less than n/2 sets. The post constructs F=P(U) minus k odd cyclic doubled windows on m=2k points, giving ebar=Theta(n^{log_4 3} log n), and asks if one can beat this order. Aaron Meyerowitz's answer gives a comparable projective geometry example on odd ambient size. Targeted primary-source review on 2026-12-27 re-read the original question and Aaron Meyerowitz's September 3 answer. The known cyclic and projective constructions are credited; the exact all-ambient antichain optimum and arbitrary near-full restricted lower barrier are distinct scoped statements. Historical priority unconfirmed. The new result proves the exact optimal count for every ambient size in the antichain-deletion regime, and asymptotic optimality in a larger arbitrary near-full regime. Unrestricted problem remains open.

## Theorem A: exact antichain optimum
Assume |U|=m≥2, D⊂P(U) is a nonempty antichain (distinct deleted sets incomparable under inclusion), F=P(U)\D, and every point has frequency <|F|/2. Put h(s)=(3^s+1)/2−2^s for integer s≥0. Then the minimum possible ebar(F), jointly over all choices and sizes of D for given m, is
- m=2l and l odd: l h(l+1);
- m=2l and l even: l h(l+1)+h(l);
- m=2l+1: m h(l+1).

Note m≥2 ensures every ambient point occurs in F when D is an antichain: choose two distinct nested sets containing the point, at most one absent. Thus the hypothesis is identical to that of the source. Later general theorem explicitly takes U=union F.

### Counting reduction
Write k=|D|, n=2^m−k. Let c_x be the number of deleted sets containing x. Since F frequency of x is 2^{m-1}−c_x, the strict rare inequality is equivalent to c_x>k/2, or c_x≥floor(k/2)+1. Thus ∑_{D∈D}|D|=∑_x c_x≥m(floor(k/2)+1).
Every proper subset of a deleted D is retained because D is an antichain. Unordered distinct proper-subset pairs with union D are exactly h(s), s=|D|, by assigning each element to A only/B only/both (3^s ordered possibilities), excluding all pairs with A=D or B=D (2*2^s−1 cases), and dividing remaining count by 2. This also gives h(0)=h(1)=0. The bad pairs for different D disjoint since their union differs. Hence ebar=∑h(|D|).

### Convex supporting lines
Let Δ_s=h(s+1)−h(s)=3^s−2^s; nonnegative and strictly increasing for s≥0. Any supporting line through (r,h(r)) with slope between Δ_(r−1) and Δ_r lies below h at all nonnegative integer arguments.

Even m=2l, l≥1. For odd k, ∑s≥kl+l; for even k, ≥kl+2l. The supporting line h(s)≥h(l+1)(s−l) is valid: h(l+1)−Δ_l=(3^l+1)/2−2^l≥0 (for l=1 equality, larger l positive), and Δ_(l+1)−h(l+1)=(3^(l+1)−1)/2>0. It gives ebar≥l h(l+1), and for even k, ≥2l h(l+1). This proves the desired lower bound if l odd.

If l even (l≥2), an odd k cannot equal l. If k≥l+1, use h(s)≥h(l)+(s−l)Δ_l. Then ∑h(s)≥k h(l)+lΔ_l=l h(l+1)+(k−l)h(l)≥l h(l+1)+h(l). If k≤l−1, use h(s)≥h(l+1)+(s−l−1)Δ_(l+1). Summing yields ≥l h(l+1)+(l−k)(Δ_(l+1)−h(l+1)), which is >l h(l+1)+h(l), since Δ_(l+1)−h(l+1)=(3^(l+1)−1)/2>h(l). Even k gives ≥2l h(l+1)>l h(l+1)+h(l) as above. Thus exact strengthened lower bound.

Odd m=2l+1, l≥1. The supporting line h(s)≥2h(l+1)(s−l−1/2) is valid: 2h(l+1)−Δ_l=2*3^l+1−3*2^l>0, and Δ_(l+1)−2h(l+1)=2^(l+1)−1>0. The incidence bound gives ∑(s−l−1/2)≥m/2 for odd k and ≥m for even k. Hence ∑h(s)≥m h(l+1).

### Constructions attaining every case
1. m=2l with odd l: original source's construction. k=l, U=Z_k×{0,1}, D_j=(j+{0,...,(k−1)/2})×{0,1}. All sets size k+1=l+1; each point appears (k+1)/2 times; distinct equal-sized sets form antichain. Works k=1 as single full set deletion.
2. m=2l with even l≥2: take k=l+1 odd, start with the same doubled cyclic construction on 2k points. Remove from ambient universe one point above position 0 and one above position (k−1)/2, leaving 2k−2=m points. The two positions' sets of containing windows have size (k+1)/2 each, intersection size exactly 1: intervals of starts of length (k+1)/2 at cyclic separation (k−1)/2 meet once. Thus every deleted window loses at least one point, exactly one loses two. The resulting one set size k−1=l; all other k−1=l sets size k=l+1. Antichain preserved: every originally differing occupied base position still has at least one point after removals; no original directional witness is lost. Each remaining point still appears (k+1)/2 windows. Cost l h(l+1)+h(l).
3. m=2l+1 odd: U=Z_m, k=m, D_j=j+{0,...,l}. All sets size l+1, distinct, each point in exactly l+1=(k+1)/2 windows. Cost m h(l+1). This is a simpler cyclic version of the posted odd projective construction, not a better asymptotic order.

## Theorem B: arbitrary near-full deletion, asymptotic barrier
Let U=union F with |U|=m→∞, D=P(U)\F arbitrary, k=|D|. Assume rare condition and k=o((3/2)^{m/2}). Then
ebar(F) ≥ (1−o(1)) E_A(m),
where E_A(m) is the exact antichain optimum in Theorem A. In particular ebar(F)=Omega(n^{log_4 3} log n), because n=2^m−k~2^m and E_A(m)=Theta(m 3^{m/2}). This is much wider than antichains, includes every polynomial/subexponential deletion count, and is not a universal theorem when F is sparse or k is larger.

Proof: same incidence bound always holds. For each deleted D of size s, there are h(s) unordered distinct proper-subset pairs with union D before accounting for other deletions. Each missing proper subset A⊂D invalidates at most 2^{|A|}≤2^s such pairs (choose its partner C containing D\A and otherwise arbitrary subset of A). Thus true pair count with union D is at least max(0,h(s)−k2^s). For all s≥floor(m/2), h(s)~3^s/2 uniformly, so k2^s/h(s)=O(k(2/3)^floor(m/2))=o(1) uniformly. Write ε_m→0 for this uniform bound. In every supporting-line argument of Theorem A, the affine line L(s) is nonpositive at s<floor(m/2) (check directly from expressions above; in the k≥l+1 case, L(l−1)=h(l)−Δ_l<0). For s≥floor(m/2), true cost≥(1−ε_m)h(s)≥(1−ε_m)L(s); for smaller s the same inequality holds by nonnegativity. Sum and apply the same incidence bounds and cases. The result follows. Antichain attaining examples have k=O(m), so this is asymptotically tight in the indicated regime (ambient m may give slightly different n values, not a pointwise prescribed n theorem).

## Controls
A non-antichain sparse family can violate the ambient-size optimum: m=4, F={empty,{0,1,2},{3}}. All points have freq1<3/2, exactly one bad pair, far below 13. Thus the general sparsity regime remains genuinely open. No claim on minimum n or a full union-closed sets conjecture.

## Exact checker (hosted JS, independent direct unions)
```js
function H(s){return (3n**BigInt(s)+1n)/2n-2n**BigInt(s)}
function pop(x){let n=0;while(x){n++;x&=x-1n}return n}
function optimum(m){let l=Math.floor(m/2);return m%2?BigInt(m)*H(l+1):BigInt(l)*H(l+1)+(l%2?0n:H(l))}
function construct(m){
 let l=Math.floor(m/2),k,labels,sets=[];
 if(m%2){k=m;labels=Array.from({length:m},(_,i)=>i)}
 else if(l%2){k=l;labels=Array.from({length:m},(_,i)=>Math.floor(i/2))}
 else{k=l+1;labels=Array.from({length:2*k},(_,i)=>Math.floor(i/2)).filter((_,i)=>i!==0&&i!==k-1)}
 for(let j=0;j<k;j++){
  let mask=0n;for(let i=0;i<m;i++)if((labels[i]-j+k)%k<=Math.floor(k/2))mask|=1n<<BigInt(i);sets.push(mask)
 }
 return sets
}
let cons=0,pairs=0;
for(let m=2;m<=100;m++){
 let A=construct(m),k=A.length,f=Array(m).fill(0),cost=0n;
 for(let i=0;i<k;i++){
  cost+=H(pop(A[i]));for(let j=0;j<m;j++)if(A[i]>>BigInt(j)&1n)f[j]++;
  for(let j=0;j<i;j++)if((A[i]&A[j])===A[i]||(A[i]&A[j])===A[j])throw Error('containment');
 }
 if(f.some(x=>2*x<=k)||cost!==optimum(m))throw Error('construct '+m);cons++;
 if(m<=12){
  let absent=new Set(A.map(Number)),F=Array.from({length:1<<m},(_,i)=>i).filter(x=>!absent.has(x)),bad=0;
  for(let i=0;i<F.length;i++)for(let j=0;j<i;j++){if(absent.has(F[i]|F[j]))bad++;pairs++}
  if(BigInt(bad)!==cost)throw Error('direct')
 }
}
let exhaustive=[];
for(let m=2;m<=5;m++){
 let N=1<<m,all=0,eligible=0,best=Infinity,witness=null,A=[];
 function dfs(next){
  all++;
  let k=A.length,covered=Array(m).fill(0);
  for(let x of A)for(let i=0;i<m;i++)if(x>>i&1)covered[i]++;
  if(covered.every(x=>2*x>k)){
   eligible++;let D=new Set(A),F=Array.from({length:N},(_,i)=>i).filter(x=>!D.has(x)),e=0;
   for(let i=0;i<F.length;i++)for(let j=0;j<i;j++)if(D.has(F[i]|F[j]))e++;
   if(e<best){best=e;witness=A.slice()}
  }
  for(let x=next;x<N;x++){if(A.some(y=>(x&y)===x||(x&y)===y))continue;A.push(x);dfs(x+1);A.pop()}
 }
 dfs(0);if(BigInt(best)!==optimum(m))throw Error('exhaustive');
 exhaustive.push({m,all,eligible,best,witness});
}
let negatives=[];
for(let m=2;m<=4;m++){
 let N=1<<m,best=Infinity,witness=null;
 for(let z=0;z<1<<N;z++){
  let F=[];for(let i=0;i<N;i++)if(z>>i&1)F.push(i);
  let cov=Array(m).fill(0);for(let x of F)for(let i=0;i<m;i++)if(x>>i&1)cov[i]++;
  if(cov.some(x=>x===0||2*x>=F.length))continue;
  let e=0;for(let i=0;i<F.length;i++)for(let j=0;j<i;j++)if(!(z>>(F[i]|F[j])&1))e++;
  if(e<best){best=e;witness=F}
 }
 negatives.push({m,best,witness,antichainBest:String(optimum(m))})
}
text({cons,pairs,exhaustive,negatives});

```

Output: constructions for m2..100 (99), 11,117,413 unordered union pairs checked directly for m2..12. Full antichain enumeration for m=2,3,4,5 totals 6,20,168,7581; eligible 1,2,12,175; exact optima 1,3,13,30. Witness deleted masks [3], [3,5,6], [3,13,14], [7,11,21,26,28]. Independent all-family sparse negative m2,3,4 minima1,1,1, witnesses F masks [0,1,2], [0,3,4], [0,7,8]. All PASS.


## Independent scoped review (2026-12-27)
Reran the recorded exact checker: 99 constructions, 11,117,413 direct unordered union checks; full antichain enumeration through m=5 gives 1,3,13,30. The unrestricted sparse family negative control remains essential. No claim to solve the unrestricted union-closed sets conjecture or the full question.
