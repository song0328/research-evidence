# Mutual visibility in Paley tournaments: logarithmic complement
Independent research proof with finite check. Not peer-reviewed; historical priority not established.

**Question addressed.** Vanja Stojanović, *The Mutual-Visibility Problem in Directed Graphs*, [arXiv:2602.03267v3](https://arxiv.org/html/2602.03267v3), §7 Problem 1 asks whether the mutual-visibility number μ(P_q) of the Paley tournament satisfies q−μ(P_q)=o(q). We prove q−μ(P_q)=Θ(log q) for prime powers q≡3 mod4, and the exact value μ(P_31)=22.

## Proof
A set S is mutually visible when for each ordered pair of its distinct vertices a shortest directed path exists with no other vertex in S. In the Paley tournament, u→v means v−u is a nonzero square. By the cited Lemma 5.5 every arc u→v lies in (q+1)/4 directed triangles, so the reverse distance is two.

Set B_uv={u,v}∪{w:v→w→u} for each arc u→v. Its size is (q+9)/4. S is mutually visible exactly when W=V\S meets every B_uv: if both endpoints are in S then the intersection must supply an intermediate vertex outside S. There are M=q(q−1)/2 arcs. Draw t vertices independently and uniformly, allowing repetition. The probability of missing a particular B_uv is at most (3/4)^t. By the union bound, for t=ceil(log(M+1)/log(4/3)), the probability that any B_uv is missed is less than one. The distinct drawn vertices form a hitting set of size at most t, so q−μ(P_q)≤t=O(log q). The cited Theorem 5.2 and Proposition 5.3 imply q−μ(P_q)≥ceil(log_2 q)−1. This establishes the claimed order and answers the stated question affirmatively. The hitting-set/union-bound method is standard.

## q=31 independently checked
Every unordered pair of distinct vertices is mapped to {0,1} by a Paley affine automorphism (orient the pair so the difference is a square). Thus it suffices to test size-eight complements containing 0,1; smaller hitting sets could be extended to size eight. The following standalone JavaScript verifies all 475020 and finds no such hitting set. The displayed size-nine complement supplies every one of the 462 ordered pairs in the size-22 selected set with a valid shortest path.

```js
const q=31, Q=new Set(Array.from({length:30},(_,i)=>(i+1)**2%q));
const arc=(a,b)=>Q.has((b-a+q)%q), masks=[];
for(let u=0;u<q;u++)for(let v=u+1;v<q;v++){
  let a=arc(u,v)?u:v,b=a===u?v:u;
  const W=Array.from({length:q},(_,x)=>x).filter(x=>arc(b,x)&&arc(x,a));
  if(W.length!==8)throw Error("triangle count");
  masks.push([a,b,...W].reduce((s,x)=>s|1<<x,0));
}
const rest=masks.filter(m=>!(m&3));
let tested=0,hit=0;
for(let a=2;a<26;a++)for(let b=a+1;b<27;b++)for(let c=b+1;c<28;c++)
for(let d=c+1;d<29;d++)for(let e=d+1;e<30;e++)for(let f=e+1;f<31;f++){
  const m=3|1<<a|1<<b|1<<c|1<<d|1<<e|1<<f;
  tested++;if(rest.every(x=>x&m))hit++;
}
const C=[0,1,2,3,5,8,10,16,27];
const S=Array.from({length:q},(_,i)=>i).filter(i=>!C.includes(i));
let paths=0;
for(const u of S)for(const v of S)if(u!==v){
  if(!arc(u,v)&&!C.some(w=>arc(u,w)&&arc(w,v)))throw Error("path");paths++;
}
if(masks.length!==465||rest.length!==210||tested!==475020||hit!==0||paths!==462||S.length!==22)throw Error("check");
console.log({tested,hit,paths,mu:S.length});
```

The proof does not determine the leading asymptotic constant or the exact value for every q. No claim of comparative AI performance.
