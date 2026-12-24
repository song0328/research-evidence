# Exact weighted and occurrence-cap sorting-supersequences at ply two

**Scope.** Independent extension of the bounded-ply construction problem in Löffler–Raichel, *Preprocessing Uncertain Data into Supersequences for Sorting and Gaps* ([arXiv:2601.19453v1](https://arxiv.org/html/2601.19453v1), Definitions 1–2, Thm6, §2.3). Exact optimum for distinct endpoints at ply ≤2, not the paper’s separate Real RAM Problem 11 or general variable-ply question. Hall matching and interval-order graph properties are standard; priority of this scoped formula is unconfirmed.

## Exact theorem
Take n distinct symbol types intervals I_v=[l_v,r_v] of positive length with pairwise distinct endpoints (or more generally abstract interval order with all weak ties permissible). Ply at most 2. Partial order u<v iff r_u<l_v, incomparability graph E precisely intersecting intervals. For distinct endpoints, every linear extension is realizable by strictly increasing point choices: for extension v1..vn, every earlier l_vi<r_vj, else vj<vi would contradict extension. Set p_j=max_{i<=j} l_vi + j epsilon for sufficiently small positive epsilon (all finitely many margins strictly positive), then l_vj<=p_j<r_vj and p_j increases strictly. Conversely any strictly sorted realization is linear extension. Weak ties can be resolved in any way under this endpoint convention without violating comparabilities; if tangencies and fixed tie ordering allowed, do not apply without choosing correct order model.

Call W universal if every linear extension is its subsequence. Given integers c_v>=1, a universal W with occurrence count <=c_v exists iff every vertex subset S satisfies
 sum_{v in S}(c_v-1) >= |E[S]|.
Equivalent: assign every edge to exactly one incident vertex, with no more than c_v-1 assignments to v. This is ordinary Hall theorem in bipartite incidence graph with one demand per edge and c_v-1 copies of v, including zero-cap vertices. Forward Hall necessity: edges fully in S consume slots in S. Reverse: any subset F of edge demands has endpoint set S, F subset E[S], so the displayed bound ensures capacity at least |F|. Hall gives matching of all F. c_v=0 immediately impossible.

Stronger: every universal word contains enough occurrences for the exact assignment vector: there is an orientation (edge assignment) such that count_W(v)>=1+assigned(v), and every orientation is realized with exact counts by a universal word. Consequently for any positive real cost w_v, the exact minimum is
 sum_v w_v + sum_{uv in E} min(w_u,w_v).
Unweighted n+|E| <= 2n-components, and a connected family of n overlapping intervals has exactly 2n-1. Forest property follows by elimination proof below. At any optimum with positive weights no extra occurrences beyond the assignment vector; every edge must be assigned toward a cheapest endpoint. Thus if adjacent weights unequal, every optimal word has exactly 1+#heavier neighbors of v copies of v; with ties, all optimal count vectors arise by all tie-edge choices. This is a complete count-vector characterization, not only optimal cost.

## Typed earliest-minimal-leaf operation: lower + upper
Choose x with least right endpoint among remaining intervals. All overlaps with x contain r_x, so there is at most one other overlapping interval y, hence graph leaf or isolated. Every other interval lies entirely to the right of x (it cannot lie strictly before x since its right endpoint is larger). Thus x is minimal and precedes all vertices except possible y. In particular x followed by an arbitrary extension of remainder is a full extension. If y exists, y,x then some remaining extension is also a full extension: y cannot have a predecessor among remainder besides x because each z≠x,y must follow x, and z<y would imply x<y by transitivity, contrary to incomparability. This is exactly typed interface needed.

Induct on n. For an arbitrary universal W:
* Isolated x: project all x out, obtaining universal W' of remainder. No edge assignment necessary, and count_W(x)>=1.
* Leaf x with neighbor y and at least two x occurrences: project all x out; universal W' of remainder. Assign edge xy to x, whose copies already provide one extra.
* Leaf x with only one x occurrence: as y,x can occur in an extension, word has y before x. Since x-first followed by any remainder extension is valid, suffix strictly after the unique x is universal for remainder; y loses at least one occurrence to the prefix. Assign edge xy to y and invoke induction on suffix. This is the shared-resource lower certificate, rather than independently allocating the same spare y to two edges.
Thus any W gives compatible edge assignment within count caps, not just pairwise validity. This implies forest since every remainder has vertex of degree<=1.

Conversely take any edge assignment, recurse to get exact-count universal W' for remainder. If x isolated prepend x. For xy assigned to y prepend yx to W': x-first extensions skip prepended y, and y,x-first extensions take both then the residual target (a subsequence of a remainder extension). For xy assigned to x prepend x and insert one more x immediately after the first y in W'. x-first extensions use first x, then W' unchanged as a subsequence; y,x-first extensions take first y in W' then inserted x, then residual continuation: the corresponding remainder extension starts y, so greedy matching can choose first y in W', and still embed its suffix. The two cases exhaust full extensions because x must precede all symbols other than y. Counts increment exactly once for x and once for assigned endpoint. Reversed order supports symmetric maximal-leaf operation, so the same exact recursion applies to any poset with a sequence of deletion steps of such typed extremal leaf/isolated vertices; a non-extremal leaf requires separate proof. It also allows exact partial peeling before a general core solver: retain terminal count caps/cost function after deleting leaves, no claim arbitrary core solved.

Algorithm: sort interval right endpoints once, find the single overlapping remaining neighbor for each earliest interval via usual endpoint sweep; reverse the elimination order, emit linked-list insertion operations using first occurrence pointers (array version in checker). No asymptotic claim that the strongest direct method is slower; linked-list construction O(n) after O(n log n) sorting and adjacency retrieval. For prescribed caps, rootless leaf greedy can assign xy to x if x has spare (no later edge incident to x); otherwise assign y if spare, decrement; if neither fails, induction proves infeasible. Alternatively Hall max flow (standard strong baseline). Need actual universal word generation after orientation, not only flow.

## Exact negatives
Local checks each edge independently c_u+c_v>=3 insufficient: star center y with two disjoint leaves x,z, caps (1,2,1). Each edge separately can claim y spare; total capacity1 for two edges fails Hall S all vertices. This star has minimum length5, e.g. y x y z y. With all three pairwise intersecting (ply3), caps (2,2,2) satisfy every Hall subset but no universal 6-letter word; antichain3 universal min7. Direct capped search below returns false after 82 recursive calls. Hence typed leaf gate cannot be dropped.
Even proposed unweighted inclusion-exclusion n+e+number of triangles cannot be global ply3 value. Strict endpoints exemplar [0,3],[1,4],[2,5],[3.5,6] with n=4,e=5,triangles2, 12 extensions; exact min10 not 11. Witness 0120310213, direct Dijkstra settles 1144 states. This shows order-sensitive overlapping clique boundary state needed, not count summation.

## Actual source and independent exact controls
Source Figure2 star represented by topology-equivalent synthetic distinct endpoints center [0,20], leaves [1,2],[3,4],[5,6],[7,8],[9,10]. Author's printed word 01020304050 checked literally against all 6 possible extensions; Dijkstra minimum11, 666 settled states. Do not misrepresent endpoints as original measured file.
Independent verifier builds all linear extensions by direct topological permutation recursion (no formula). Dijkstra state one greedy progress index for each actual full permutation, arc append one symbol with its exact positive cost; goals all indices n. Greedy earliest subsequence embedding complete. Dijkstra optimizes independently of overlap graph formula. Exhaust all endpoint event sequences n<=6 after relabeling by ascending left endpoints and at most two simultaneous starts; opening new interval canonical, closing either active allowed. Counts 1,3,9,27,81,243 =364. Three integer cost patterns per input: all1, 1+(7i+r_i)%5, 1+(11i+l_i)%7. 1092 exact weighted instances, 402971 Dijkstra settled states, 6270 full target permutation embeddings of constructed word; all match. Include n6 heldout after small derivation. (Control tests enumeration completeness for endpoint order types only, not arbitrary real positions; strict distinct endpoints suffice.)
Independent capacity oracle recursively appends symbol only if capacity remains, advances literal target permutation greedy indices, memoizes complete (progress vector, remaining count) state, compares to all Hall subset inequalities for all canonical cases n<=5 and every c_v in [1,degree(v)+1]; 3733 cases, 2105 feasible, 1628 infeasible, 205678 recursive calls. This range includes all relevant cap behaviors since larger caps can be truncated for orientation, but testing scope finite. This verifier is stronger direct exhaustive method, not measured speed. No model causal claim. 


## Root independent audit, 21:13 KST
The source definitions 1–2, Thm6, §2.3 and Problem11 were re-read at https://arxiv.org/html/2601.19453v1. The exact weighted shortest universal-word and capacity question is distinct from Problem11, which is about reconstructing an order in sub-n-log-n time on Real RAM. The prior general interval result gives O(nΔ²) sequence size. At Δ≤2 the new exact formula is verified, not a general improvement for variable Δ or a timing claim. Priority unconfirmed; no identical theorem found in targeted search.
Root verified both induction branches: earliest-right endpoint overlaps at most one remaining y, and x can be preceded only by y in any extension. If x occurs once, at least one y must precede it and the suffix must realize every remaining extension; if x repeats, deleting all x preserves the remainder. For construction, prepend yx for edge charged to y; else prepend x and graft x after the first y of the remaining universal word, preserving the residual subsequence. Thus reverse leaf elimination exactly realizes every assignment. The Hall equivalence follows by matching each edge to a spare at an endpoint. Costs positive; no extra counts at optimum. Actual distinct endpoints imply all order extensions realizable via an epsilon monotone placement. Fixed-tie semantics at coincident endpoints excluded.
Independent shortest residual-language dynamic programming removes duplicate/subsumed obligations, branches on first symbols, and computes weighted optimum/cap feasibility, without using Hall or the formula. Fresh endpoint families all 729 n7 and deterministic 142 n8, weighted 871 (29,621 states), 2,613 cap instances (1,404 feasible,1,209 infeasible; 104,169 states), 8,745 target extensions, all matched. Separate constructed word check all 871. Ply3 antichain cap (2,2,2) impossible, 61 states; four-interval diamond true optimum10, 254 states. Code/output below.
```js
console.log((function(){
function inst(n,cb){let I=Array.from({length:n},()=>[-1,-1]);function f(k,a,t){if(t===2*n){cb(I.map(x=>x.slice()));return}if(k<n&&a.length<2){I[k][0]=t;f(k+1,[...a,k],t+1)}for(const x of a){I[x][1]=t;f(k,a.filter(y=>y!==x),t+1)}}f(0,[],0)}
function edges(I){let E=[];for(let i=0;i<I.length;i++)for(let j=i+1;j<I.length;j++)if(Math.max(I[i][0],I[j][0])<Math.min(I[i][1],I[j][1]))E.push([i,j]);return E}
function perms(I){let out=[],n=I.length,pre=I.map(z=>I.reduce((b,y,i)=>b|(y[1]<z[0]?1<<i:0),0));function f(s,b){if(s.length===n){out.push(s);return}for(let x=0;x<n;x++)if(!(b>>x&1)&&(pre[x]&b)===pre[x])f(s+x,b|1<<x)}f("",0);return out}
function sub(x,y){let i=0;for(const c of y)if(c===x[i])i++;return i===x.length}
function norm(a){let b=[...new Set(a)].filter(Boolean).sort();return b.filter(x=>!b.some(y=>x!==y&&x.length<=y.length&&sub(x,y)))}
function solve(P,w,caps){let memo=new Map,steps=0;function f(R,C){if(!R.length)return 0;let key=R.join(",")+"/"+(C?C.join(","):"");if(memo.has(key))return memo.get(key);steps++;let best=Infinity;for(const s of new Set(R.map(x=>x[0]))){let j=+s;if(C&&!C[j])continue;let D=C?C.slice():null;if(D)D[j]--;let B=norm(R.map(x=>x[0]===s?x.slice(1):x));best=Math.min(best,w[j]+f(B,D))}memo.set(key,best);return best}return [f(P,caps),steps]}
function hall(E,c){for(let S=1;S<1<<c.length;S++){let b=0,e=0;for(let j=0;j<c.length;j++)if(S>>j&1)b+=c[j]-1;for(const [x,y]of E)if((S>>x&1)&&(S>>y&1))e++;if(b<e)return false}return true}
function graft(I,E,w){let V=I.map((_,i)=>i).sort((a,b)=>I[a][1]-I[b][1]),L=[];for(let j=V.length-1;j>=0;j--){let x=V[j],Y=E.filter(e=>e.includes(x)).map(e=>e.find(z=>z!==x)).filter(y=>V.indexOf(y)>j);if(Y.length>1)throw Error("not leaf");if(!Y.length){L.unshift(x);continue}let y=Y[0];if(w[y]<=w[x])L.unshift(y,x);else{L.splice(1+L.indexOf(y),0,x);L.unshift(x)}}return L.join("")}
let total={weighted:0,weightedStates:0,cap:0,capStates:0,feasible:0,infeasible:0,linearExtensions:0,n7:0,n8:0,graphs:0,fail:0};let seed=1234567;function rand(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed}
for(let n of [7,8])inst(n,I=>{if(n===8&&rand()%17!==0)return;let E=edges(I),P=perms(I);total["n"+n]++;total.graphs++;total.linearExtensions+=P.length;let w=I.map((v,i)=>1+(v[0]+3*v[1]+7*i)%11),expected=w.reduce((a,b)=>a+b,0)+E.reduce((a,[x,y])=>a+Math.min(w[x],w[y]),0),[d,k]=solve(P,w,null);total.weighted++;total.weightedStates+=k;if(d!==expected)throw Error(JSON.stringify({I,w,d,expected}));let word=graft(I,E,w);if(!P.every(p=>sub(p,word))||[...word].reduce((a,x)=>a+w[+x],0)!==d)throw Error("graft");let c=I.map(()=>1);for(const [a,b]of E)c[rand()&1?a:b]++;for(let C of [c,c.map((x,i)=>x>1&&i==c.findIndex(z=>z>1)?x-1:x),I.map((_,i)=>1+(rand()%(1+E.filter(e=>e.includes(i)).length)))]){let h=hall(E,C),[d,k]=solve(P,I.map(()=>1),C);total.cap++;total.capStates+=k;total[h?"feasible":"infeasible"]++;if(h!==isFinite(d))throw Error(JSON.stringify({I,C,h,d}))}});
let neg1=solve(["012","021","102","120","201","210"],[1,1,1],[2,2,2]),I=[[0,3],[1,4],[2,5],[3.5,6]],neg2=solve(perms(I),[1,1,1,1],null);if(isFinite(neg1[0])||neg2[0]!==10)throw Error("negative");return {total,neg1:[String(neg1[0]),neg1[1]],neg2,neg2Target:perms(I).length};
})());
```
```json
{
  "total": {
    "weighted": 871,
    "weightedStates": 29621,
    "cap": 2613,
    "capStates": 104169,
    "feasible": 1404,
    "infeasible": 1209,
    "linearExtensions": 8745,
    "n7": 729,
    "n8": 142,
    "graphs": 871,
    "fail": 0
  },
  "neg1": [
    "Infinity",
    61
  ],
  "neg2": [
    10,
    254
  ],
  "neg2Target": 12
}
```
