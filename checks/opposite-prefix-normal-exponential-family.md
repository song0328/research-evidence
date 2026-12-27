# Exponentially many opposite prefix-normal forms with one form fixed

**Scope:** Exponential order, not exact maximum or limiting rate. Single-symbol equivalence class size alone is not the claim.

**Prior-work review (27 December 2026):** Burcsi et al. §5 asks about opposite normal forms; prior collapsing/class-size and word-chain works concern single-symbol classes. This gives an actual opposite-form exponential family. Primary source: https://arxiv.org/pdf/1611.09017.

# Exponential number of zero-normal forms with fixed one-normal form
Public combinatorics on words, 2026-12-24. 

Primary open question: Péter Burcsi, Gabriele Fici, Zsuzsanna Lipták, Frank Ruskey, Joe Sawada, On Prefix Normal Words and Prefix Normal Forms, TCS 659 (2017), 1–13; arXiv:1611.09017, https://arxiv.org/abs/1611.09017 , §5 explicitly asks how many distinct PNF0 values can arise with PNF1 fixed. Later primary studies On Collapsing Prefix Normal Words https://arxiv.org/abs/1905.11847 and Word Chain Generators for Prefix Normal Words https://arxiv.org/abs/2508.19619 concern sizes/structures of single-symbol equivalence classes, different from counting distinct opposite normal forms. On Infinite Prefix Normal Words, https://arxiv.org/abs/1811.06273, §5.2 relates normal forms to Abelian complexity. Targeted literature search did not identify this exponential fixed-one-normal-form/opposite-form result; no priority claim without further review. The known near-exponential number of members of a single PNF1 class alone does NOT establish many distinct PNF0.

Definitions: For binary w, let F_b(w,k) be maximum number of occurrences of b in any contiguous factor of length k, with F_b(w,0)=0. The b-prefix-normal form is determined bijectively by F_b over all lengths (the successive differences for 1; complemented differences for 0). Define H(n)=max over one-normal forms u of the number of distinct zero-normal forms of words of length n having PNF1=u.

Theorem: H(n) ≥ 2^{floor((n−16)/8)} for n≥24. In particular H(8m+16)≥2^m for every m≥1, and log H(n)=Θ(n). The trivial upper H≤2^n gives the exponential order but not exact value or limiting exponent. Recovering the 0-normal form from the 1-normal form alone is impossible and any lossless additional code for the other normal form requires at least floor((n−16)/8) bits in the worst case (for fixed-length code, or worst-case prefix-free code). This applies to binary jumbled matching: when one-normal form fixes maxima of 1 count, differing zero-normal forms imply a substring Parikh query with differing answer via differing minimum 1 counts.

Construction. Given X=x_1…x_m∈{0,1}^m, let B(0)=01, B(1)=10. W=B(X reverse(X)), i.e. concatenate 2m length-two blocks with palindromic orientations. Let V=1100 W 1100 (length 4m+8, exactly 2m+4 ones). Choose L=2m+4+r with r≥0, and w=1^L V 1^L (length 8m+16+2r). Optional append a single 0 at end. We prove all 2^m choices have exactly the same F_1 but pairwise distinct F_0.

Lemma A (end envelope). For every t in [0,|V|] the maximum of the 1 count in the length-t prefix and suffix of V is independent of X. For t≤4 both segments are fixed. For 4≤t≤4+4m their anchors contribute 2 ones each, and the rest consists of floor((t−4)/2) full blocks of W plus at most one bit. The outward sequence of blocks from the right is the same orientation list as from the left but each block is read reversed. Thus at an odd partial-block position the two endpoint bits are complementary; max=1. Even positions have the same sum from complete blocks. For t>4+4m all of W is included at both ends and extra anchor bits fixed. Hence the envelope is fixed.

Lemma B (all-one guard). For any V of length v with total 1 count ≤L, F_1(1^L V 1^L,k) is k for k≤L; for L<k≤L+v it equals L+max(ones(prefix_{k−L}V),ones(suffix_{k−L}V)); and for k>L+v it is k−zeros(V). To justify middle formula: if a factor lies wholly inside V it contains ≤L ones; if it intersects exactly one guard, extend its guard portion to full L by shifting the factor toward that guard's outer endpoint, replacing V bits by ones, attaining the appropriate prefix/suffix candidate. A factor intersecting both guards contains all of V, yielding k−zeros(V), at most the candidate because a partial V segment has no more zeros than all V. For k>L+v all factors meet both guards and contain all V. Together with Lemma A this proves F_1 fixed for every X.

Lemma C (decode exact maximum zero counts). For 0≤t≤2m, F_0(w,2+t)=2+zeros(prefix_t W). The left 00 anchor followed by t bits of W gives this count. It is at least 2+floor(t/2) since complete blocks contribute one zero. Consider any factor of length 2+t. It cannot intersect both 00 anchors: their closest zero positions are separated by all of W and the two 1s of the right anchor, so required length ≥4m+4>2+2m. If it intersects left 00 anchor, comparing with factor beginning at the start of that anchor proves the bound: start earlier adds only ones and removes some W bits/anchor zeros; start s≥1 into the anchor drops s zeros and adds only s bits at the end, with ≤s new zeros. If it does not intersect the left 00 anchor, it can have zeros only from W or right 00. Any contiguous W segment of length ℓ contains at most ℓ/2+1 zeros (complete blocks have one zero; at most two partial boundary blocks). If it meets W but no right 00, its zeros are ≤(2+t)/2+1, hence as integer ≤2+floor(t/2). If it meets both W and right 00, let s≤2 count right zeros included. The entire 11 separator lies in the factor, so W portion length ℓ≤t−s and total zeros ≤s+ℓ/2+1≤(2+t)/2+1, same integer bound. If it does not meet W either, it has at most two zeros. This proves exact equality.

At odd t=2i−1, i=1,…,m, decoded prefix zero count is (i−1)+1{x_i=0}. Hence F_0 reveals every source bit, proving all 2^m opposite normal forms different, despite fixed F_1.

General n≥24: write n=8m+16+2r+e with m=floor((n−16)/8)≥1, 0≤r≤3 and e∈{0,1}. Use guard length L above. If e=1 append a zero. Appending zero cannot raise a previous F_1(k), since any new factor ending at that zero can shift left one step, exchanging it for a ≥0 bit; length n adds fixed total ones. At encoded lengths 2+t≤2m+2<L, a factor meeting the new final zero otherwise lies entirely in the all-one guard. It has one zero and cannot exceed the left anchor witness of at least two. Thus decoder still holds, completing all-length claim.

Direct actual checker enumerates all factors (not theorem formulas) on all 2^m choices for m=1,…,10: 2,046 complete words and pairwise distinct F0 profiles within each class, 38,914 decoder comparisons, plus 496 padded cases m≤5 across r=0,…,3 and optional zero. Explicit m=1 two length-24 words have common F1; at length3 their F0 differs 3 versus2. Negative control removes right 11 separator: X=1,t=1 gives actual 3 rather than predicted2, verifying the barrier matters. Source and actual output below. Run node verify.js.

## Native checker

function make(X,extra=0,tail=0){
 const m=X.length,M=2,L=2*m+4+extra;
 let W=(X+X.split('').reverse().join('')).replace(/./g,b=>b==='0'?'01':'10');
 let V='1100'+W+'1100';
 let w='1'.repeat(L)+V+'1'.repeat(L)+'0'.repeat(tail);
 return {w,W,V,L};
}
function extrema(w){
 let n=w.length, F1=Array(n+1).fill(0),F0=Array(n+1).fill(0);
 for(let i=0;i<n;i++){
  let one=0;
  for(let j=i;j<n;j++){
   one+=Number(w[j]);
   let k=j-i+1;
   F1[k]=Math.max(F1[k],one);F0[k]=Math.max(F0[k],k-one);
  }
 }
 return [F1,F0];
}
function run(){
 let words=0,checks=0,profiles=0,tailchecks=0,example=[];
 for(let m=1;m<=10;m++){
  let base=null,distinct=new Set();
  for(let i=0;i<2**m;i++){
   let X=i.toString(2).padStart(m,'0'),{w,W}=make(X),[F1,F0]=extrema(w);
   let h=F1.join(',');
   if(base===null)base=h;
   if(base!==h)throw Error('F1');
   let z=0;
   for(let t=0;t<=2*m;t++){
    if(t>0)z+=W[t-1]==='0';
    if(F0[2+t]!==2+z)throw Error('decode');
    checks++;
   }
   let s=F0.join(',');
   if(distinct.has(s))throw Error('duplicate');
   distinct.add(s);words++;
   if(m===1)example.push({X,w,F1:F1.slice(0,8),F0:F0.slice(0,8)});
  }
  profiles+=distinct.size;
 }
 for(let m=1;m<=5;m++)for(let extra=0;extra<=3;extra++)for(let tail=0;tail<=1;tail++){
  let base=null,distinct=new Set();
  for(let i=0;i<2**m;i++){
   let X=i.toString(2).padStart(m,'0'),{w,W}=make(X,extra,tail),[F1,F0]=extrema(w);
   let s=F1.join(',');if(base===null)base=s;if(base!==s)throw Error('pad F1');
   let z=0;for(let t=0;t<=2*m;t++){if(t)z+=W[t-1]==='0';if(F0[t+2]!==z+2)throw Error('pad decode');}
   s=F0.join(',');if(distinct.has(s))throw Error('pad duplicate');distinct.add(s);tailchecks++;
  }
 }
 // Mutation: remove the two-one separator before right zero run:
 // find a real input for which encoded maximum is wrong.
 let neg=null;
 for(let m=1;m<=6&&!neg;m++)for(let i=0;i<2**m&&!neg;i++){
  let X=i.toString(2).padStart(m,'0'),{W,L}=make(X),w='1'.repeat(L)+'1100'+W+'00'+'1'.repeat(L);
  let [,F0]=extrema(w),z=0;
  for(let t=0;t<=2*m;t++){if(t)z+=W[t-1]==='0';if(F0[2+t]!==2+z){neg={X,t,expected:2+z,actual:F0[2+t]};break;}}
 }
 if(!neg)throw Error('control failed');
 return {words,checks,profiles,tailchecks,example,neg,status:'ALL_PASS'};
}

console.log(run());

## Actual output
{
  "words": 2046,
  "checks": 38914,
  "profiles": 2046,
  "tailchecks": 496,
  "example": [
    {
      "X": "0",
      "w": "111111110001011100111111",
      "F1": [
        0,
        1,
        2,
        3,
        4,
        5,
        6,
        7
      ],
      "F0": [
        0,
        1,
        2,
        3,
        3,
        4,
        4,
        4
      ]
    },
    {
      "X": "1",
      "w": "111111110010101100111111",
      "F1": [
        0,
        1,
        2,
        3,
        4,
        5,
        6,
        7
      ],
      "F0": [
        0,
        1,
        2,
        2,
        3,
        3,
        4,
        4
      ]
    }
  ],
  "neg": {
    "X": "1",
    "t": 1,
    "expected": 2,
    "actual": 3
  },
  "status": "ALL_PASS"
}