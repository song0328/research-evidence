# full strong Lubell conjecture and equality classification
Primary Yuan Si, Lubell Bounds and the Poset Ramsey Number of (A⊊B)∥C, arXiv:2612.37543v1 22 Dec 2026, https://arxiv.org/html/2612.37543v1 Definition1.4, Conj1.5 (strong), Conj1.6/Theorem1.7 (weak proved), Lemma3.1, Lemmas2.4–2.6, Definition5.1 source low-dimensional exact maxima. This paper proves only weak 1+1/(n+2), and source Ramsey result already proved, NOT a new application claim. Registry https://isitsolved.com/posed item posed-6988 reproduces strong open statement. Read-only; no POST. Prior exact title, author, ID and AI registry search (TrureTuring, Hexagonmath, aiXiv, Zenodo, EvidencePress, Luminary, AIRR, isitsolved) retrieved no matching solution. No firstness claim. Standard Lubell–Yamamoto–Meshalkin inequality and source rank monotonicity credited.

Theorem: for n≥4, legal F (excludes ∅ and [n], no comparable pair A⊊B with third member incomparable to both) has λ_n(F)≤1+1/C(n,2), sharp. Furthermore equality holds exactly for families of all singletons in Ω, Ω itself, and all (n−1)-subsets containing Ω, where |Ω|∈{2,n−2}. Thus exactly C(4,2)=6 extremizers n4; exactly 2C(n,2) for n≥5.

Proof by strong induction for n≥4. Base w=2,3 known source exact max1. Elementary w=2 antichain; w=3 all proper subsets have weight1/3; if nonantichain pick singleton a⊂2set B, squeezing criterion allows at most one other singleton b∈B or 2set B' containing a besides those two; both together are forbidden since a⊂B' and b is incomparable with both. Thus at most3. Empty ground size1 has no legal nonempty family. If F antichain λ≤1 by standard LYM. Otherwise let L be all its nonmaximal members, A its maximal elements (antichain). L nonempty. Every X∈L strictly contained in EVERY M∈A: take M0 maximal with X⊊M0; if M distinct, maximal M0,M incomparable. If X not contained in M then M cannot be contained in X (would not be maximal), so X and M incomparable and forbidden triple. This is also consequence source Lemma3.1. Set Ω=union of all L, w=|Ω|∈[1,n−1]. All maximal members contain Ω. Their complements are nonempty subsets of [n]\Ω, forming antichain. For Z complement of size k, ratio C(n−w,k)/C(n,k)≤(n−w)/n for k≥1 (monotonic decreasing, source Lemma2.4). Multiply LYM on n−w complement coordinates to get λ_n(A)≤(n−w)/n, strict unless all A complements singleton and exhaust all complementary coordinates (since w≥1, ratios strictly decreasing).
If w=1, L={Ω}, total ≤1. For w≥2 define eps=1 if Ω∈L, else0; L'=L\{Ω}; s=#singletons in L'. L' legal on w (excluding both endpoints). Induction and base imply λ_w(L')≤1+2/[w(w−1)] (relaxed at w2,3). Let β_r=C(w,r)/C(n,r). β_1=w/n, β_2=w(w−1)/[n(n−1)], β_r≤β_2 for r≥2 by monotonicity. Then
λ_n(L') ≤ β_2 λ_w(L')+(β_1−β_2)s/w
≤ [w(w−1)+2+s(n−w)]/[n(n−1)].
Thus adding max antichain and Ω if present,
λ_n(F)≤1+[2−(w−s)(n−w)]/[n(n−1)]+eps/C(n,w).
If eps=0, done. If eps=1, Ω itself is nonmax, hence some proper maximal set strictly contains Ω, so w≤n−2. If s<w, (w−s)(n−w)≥2, and 1/C(n,w)≤2/[n(n−1)] for w in [2,n−2], cancels. If s=w, L' has all w singleton; any size≥2 proper subset B∈L' contains singleton x but misses singleton y, so x⊂B,y incomparable both, impossible. Then L' exactly these singletons, total λ_n(F)≤w/n+(n−w)/n+1/C(n,w)≤1+2/[n(n−1)]. For any Ω size2 or n−2, given explicit family consists of three totally ordered antichain levels, proper sets only, λ=1+1/C(n,w)=target.

Equality details: eps=0 would require w=s (since n−w>0), but L' then all singletons gives ≤1. eps=1,s<w requires (w−s)(n−w)=2 (else strict), w=n−2,s=w−1; and C(n,w)=C(n,2). Every non-singleton C∈L' meeting singleton support S must contain all of S by forbidden triple; avoiding S is impossible as only one ground element remains. Thus any such proper C can only equal S, and λ_w(L')≤1 (if w=2, no distinct non-singleton proper). Strictly below relaxed inductive bound 1+2/[w(w−1)], so equality excluded. Remaining eps1,s=w implies L' all singletons, w∈{2,n−2} necessary for denominator minimum, and equality in max antichain bound requires A all n−1 sets containing Ω by strict decreasing complementary rank ratios and LYM equality. This gives classification for all n≥4.

Typed proof composition: the common-maximal boundary guard (all lower members simultaneously contained in every maximal member), previous capacity subtraction/slack accounting using rank ratio and shared residual s; exactly one possible unpriced boundary Ω. Inductive inequality explicitly charges missing singleton count times remaining coordinates, enough to absorb boundary cost. Strong direct source's Lemma3.1, Lemma2.4 and LYM supply primitives; same-facts researcher can find identical argument, no causal graph advantage.

Independent verification 1: enumerate all legal families n2..5 using direct forbidden triple check (exactly one comparable pair among three distinct). Incremental family extension prunes hereditary violations and generates all subsets in increasing mask order. All 4,30,374,11479 legal families. Exact integer weights scaled LCM of binomial denominators; maxima respectively 2/2,3/3,14/12,11/10. Among maxima n4 exactly6; n5 exactly20; all match stated extremizer form. n2,3 base counts1 and8 maximizers. Negative boundary case [n]=4, F={1},{2},{1,2},{1,2,3},{1,2,4} has λ=7/6, shows cannot omit Ω term or assert λ≤1. Without legal guard, family of all proper sets has λ=n−1, >bound n≥4. Without endpoints exclusion, full chain ∅⊊{1}⊊…⊊[n] is legal in forbidden triple sense but exceeds bound due both endpoint weights1.

Independent verification 2: exact ordinal-layer DP for all n2..50, does NOT use inductive bound. Why exact: reflexive incomparability relation is transitive (otherwise forbidden triple), hence equivalence classes are antichains and totally ordered by inclusion; orientations uniform by transitivity. Let s=union size of preceding layers and flag indicate whether this union is itself in family. Next layer's union size t≥s; if singleton, it is U of size t, allowed if t∈[1,n−1] and either t>s or flag false. New flag true. If multi-element antichain, all sets lie between prior union S and U, neither endpoint included; relative LYM in d=t−s coordinates implies best weight max_{1≤r≤d−1} C(d,r)/C(n,s+r). Attained by full relative layer, which has union U and excludes U as a member; new flag false. Inclusion strict across layers; flag prevents duplicate at t=s. All transitions increase t or change false→true at same t, acyclic. Starting (0,true) excludes empty set, proper condition excludes [n]. Stop any state, weight0. This DP is full exact direct comparator, not relying on new induction. BigInt LCM integer weights. 2499 states,541450 transitions over n2..50 all match formula; n50 denom60765578514627386400, optimum numerator60815183068516878144. No runtime/general causal claim.
Independent mathematical audit below.

```javascript

function cn(n,k){if(k<0||k>n)return 0n;let c=1n;for(let i=1;i<=k;i++)c=c*BigInt(n-i+1)/BigInt(i);return c}
function gcd(a,b){return b?gcd(b,a%b):a}
function weights(n){let denom=1n;for(let k=1;k<n;k++){let c=cn(n,k);denom=denom/gcd(denom,c)*c}return {denom,W:[...Array(n+1).keys()].map(k=>denom/cn(n,k))}}
function brute(n){
let {denom,W}=weights(n),N=(1<<n)-1, val=Array.from({length:N},(_,x)=>W[x.toString(2).replace(/0/g,"").length]);
let comp=(a,b)=>(a&b)===a||(a&b)===b, count=0,max=0n, witnesses=[],wcount=0;
function recurse(a,lo,v){count++;if(v>max){max=v;witnesses=[a];wcount=1}else if(v===max){wcount++;witnesses.push(a)};for(let x=lo;x<N;x++){let okay=true;for(let i=0;i<a.length&&okay;i++)for(let j=i+1;j<a.length;j++){let e=+comp(a[i],a[j])+ +comp(a[i],x)+ +comp(a[j],x);if(e===1){okay=false;break}}if(okay)recurse([...a,x],x+1,v+val[x])}}
recurse([],1,0n);return {n,count,denom:String(denom),max:String(max),wcount,good:n<4?null:witnesses.every(a=>{let s=a.filter(z=>(z&(z-1))===0);let O=s.reduce((x,y)=>x|y,0),w=s.length;if(w!==2&&w!==n-2)return false;let expected=[...s,O];for(let i=0;i<n;i++)if(!(O>>i&1))expected.push(N^(1<<i));return a.join(',')===expected.sort((x,y)=>x-y).join(',')})}
}
function dp(n){
let {denom,W}=weights(n),m=new Map();let trans=0;
function f(s,flag){let key=s+":"+flag;if(m.has(key))return m.get(key);
let best=0n;
for(let t=s;t<=n;t++){
 if(t<n&&t>0&&(t>s||!flag)){trans++;let v=W[t]+f(t,true);if(v>best)best=v}
 for(let r=1;r<t-s;r++){trans++;let v=cn(t-s,r)*W[s+r]+f(t,false);if(v>best)best=v}
 }
 m.set(key,best);return best
}
let ans=f(0,true),expected=n<=3?denom:denom+W[2];if(ans!==expected)throw Error(JSON.stringify({n,ans:String(ans),expected:String(expected)}))
return {n,denom:String(denom),max:String(ans),states:m.size,trans}
}
text([2,3,4,5].map(brute));
text(Array.from({length:49},(_,i)=>dp(i+2)).reduce((a,x)=>({n:x.n,states:a.states+x.states,trans:a.trans+x.trans,last:x}),{states:0,trans:0}));
```

## Independent audit
Exact primary Definition1.4 and Conjecture1.5 lines194–210, weaker Theorem1.7 lines217–221; Lemma3.1 and rank monotonicity supply prior primitives. Strong conjecture exact. Independently verified w=1, w=2,3 bases, common maximal containment, beta-r ratio, s-bound, eps=1 forces w≤n−2 since Ω is nonmax and the overall maximum is proper. The equality corner s=w−1 forces C=S and weight≤1; uniform upper maximal layer equality. No gap in induction. Independent small implementation precomputes forbidden triple bitmasks, then recursively extends hereditary families via bitmask propagation, without author's triple-test loop. Results n=2,3,4,5 counts4/30/374/11479, scaled maxima2/2,3/3,14/12,11/10, exact extremizer counts1/8/6/20 and classification n4,5. Author exact ordinal-layer DP n2..50 additional check. Exact title/ID author search and posed-6988 registry retrieved original only, no resolution in checked scope. Historical priority unconfirmed. Scoped general proof and equality classification; not new Ramsey number.
