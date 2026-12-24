# Fano triple detection minimum 13: independent audit and reproducibility
Dated 2026-12-24. Exact finite theorem for scalar maximum-independent-set gluing contexts, 7 fixed boundary labels, K_{7,4} with one designated interior slot whose neighborhood changes to a target triple. Need response +1 for the Fano lines and 0 on other triples. Interior vertices may have arbitrary boundary masks including empty/multi, with arbitrary internal graph. Exact minimum 13, not a claim about all projective planes or arbitrary context query complexity. Raw source NetworkX 3.4.2 heawood_graph LCF(14,[5,-5],7) official blob acd2fbc7a34e16023253e15ffb6a156416e4ce83 https://github.com/networkx/networkx/blob/networkx-3.4.2/networkx/generators/small.py, source read. Prior Jansen–Wulms independent set boundary equivalence https://arxiv.org/pdf/1609.09304 (Section 2), Hall matching and Fano incidence classical. Exact scoped detector minimum not found in targeted search, historical priority unconfirmed. Rated 4.7. 

Independent root lower: alternative enumerator uses fixed global line order by static eligible counts, grouped multiplicity of eligible (mask,membership) classes, decimal-base orbit canonicalization, direct adjacency reconstructed from membership intersection instead of adding/removing edge list. For each selected line choose group counts, then private nondecreasing multi masks from that line, prune exact clique gate and necessary remaining budget. No cap reached. 188 canonical configurations, 519,145 visited states and 1,253,549 branches, exact no valid n≤12 with a≥4. Separately independently enumerated all 78,125 split assignments for a=3 by literal triangle enumeration over compatibility memberships (not pair-occurrence shortcut); complete minimum13, histogram matches. Independent witness raw gluing via 128 boundary selections and recursive maximum interior clique yields baseline7 and all 35 response bits correct. Author full standalone exact replay independently re-executed without cap and obtained all expected outputs. No runtime improvement claimed.

Independent fixed-line results:
```json
[
  {
    "N": 9,
    "a": 4,
    "configs": 3,
    "visits": 67,
    "branches": 109,
    "duplicate": 0,
    "found": false,
    "cap": false
  },
  {
    "N": 10,
    "a": 4,
    "configs": 13,
    "visits": 1385,
    "branches": 2581,
    "duplicate": 0,
    "found": false,
    "cap": false
  },
  {
    "N": 10,
    "a": 5,
    "configs": 2,
    "visits": 7,
    "branches": 11,
    "duplicate": 0,
    "found": false,
    "cap": false
  },
  {
    "N": 11,
    "a": 4,
    "configs": 31,
    "visits": 28882,
    "branches": 59372,
    "duplicate": 0,
    "found": false,
    "cap": false
  },
  {
    "N": 11,
    "a": 5,
    "configs": 11,
    "visits": 1438,
    "branches": 2855,
    "duplicate": 0,
    "found": false,
    "cap": false
  },
  {
    "N": 11,
    "a": 6,
    "configs": 2,
    "visits": 7,
    "branches": 11,
    "duplicate": 0,
    "found": false,
    "cap": false
  },
  {
    "N": 12,
    "a": 4,
    "configs": 74,
    "visits": 457600,
    "branches": 1116129,
    "duplicate": 0,
    "found": false,
    "cap": false
  },
  {
    "N": 12,
    "a": 5,
    "configs": 41,
    "visits": 29519,
    "branches": 71815,
    "duplicate": 0,
    "found": false,
    "cap": false
  },
  {
    "N": 12,
    "a": 6,
    "configs": 10,
    "visits": 236,
    "branches": 658,
    "duplicate": 0,
    "found": false,
    "cap": false
  },
  {
    "N": 12,
    "a": 7,
    "configs": 1,
    "visits": 4,
    "branches": 8,
    "duplicate": 0,
    "found": false,
    "cap": false
  }
]
```
Independent split and raw witness:
```json
{
  "total": 78125,
  "best": 13,
  "valid": 21536,
  "hist": {
    "13": 308,
    "14": 3048,
    "15": 6958,
    "16": 6580,
    "17": 3381,
    "18": 1043,
    "19": 196,
    "20": 21,
    "21": 1
  },
  "base": 7,
  "det": [
    13,
    26,
    35,
    52,
    70,
    81,
    104
  ],
  "upper": {
    "V": [
      0,
      1,
      2,
      2,
      3,
      3,
      4,
      4,
      5,
      5,
      6,
      6,
      6
    ],
    "line": [
      69,
      11,
      18,
      4,
      36,
      8,
      8,
      80,
      1,
      48,
      2,
      32,
      64
    ]
  }
}
```
Full standalone replay results:
```json
[
  {
    "split": {
      "exam": 78125,
      "best": 13,
      "hist": {
        "13": 308,
        "14": 3048,
        "15": 6958,
        "16": 6580,
        "17": 3381,
        "18": 1043,
        "19": 196,
        "20": 21,
        "21": 1
      }
    }
  },
  {
    "upper": {
      "n": 13,
      "alphaInterior": 3,
      "numIndependent": 42,
      "base": 7,
      "det": [
        [
          0,
          1,
          5
        ],
        [
          0,
          2,
          3
        ],
        [
          0,
          4,
          6
        ],
        [
          1,
          2,
          6
        ],
        [
          1,
          3,
          4
        ],
        [
          2,
          4,
          5
        ],
        [
          3,
          5,
          6
        ]
      ],
      "delta": {
        "0": 28,
        "1": 7
      },
      "exact": true
    }
  },
  {
    "mutation": 2,
    "det": 10
  },
  {
    "mutation": 3,
    "det": 8
  },
  {
    "mutation": 4,
    "det": 9
  },
  {
    "mutation": 5,
    "det": 10
  },
  {
    "mutation": 6,
    "det": 9
  },
  {
    "a": 4,
    "N": 9,
    "automorphisms": 168,
    "config": 3,
    "nodes": 67,
    "branches": 109,
    "prunes": 45,
    "found": null,
    "stop": false
  },
  {
    "a": 4,
    "N": 10,
    "automorphisms": 168,
    "config": 13,
    "nodes": 1385,
    "branches": 2581,
    "prunes": 1214,
    "found": null,
    "stop": false
  },
  {
    "a": 5,
    "N": 10,
    "automorphisms": 168,
    "config": 2,
    "nodes": 7,
    "branches": 11,
    "prunes": 6,
    "found": null,
    "stop": false
  },
  {
    "a": 4,
    "N": 11,
    "automorphisms": 168,
    "config": 31,
    "nodes": 28837,
    "branches": 59300,
    "prunes": 31752,
    "found": null,
    "stop": false
  },
  {
    "a": 5,
    "N": 11,
    "automorphisms": 168,
    "config": 11,
    "nodes": 1438,
    "branches": 2855,
    "prunes": 1431,
    "found": null,
    "stop": false
  },
  {
    "a": 6,
    "N": 11,
    "automorphisms": 168,
    "config": 2,
    "nodes": 7,
    "branches": 11,
    "prunes": 6,
    "found": null,
    "stop": false
  },
  {
    "a": 4,
    "N": 12,
    "automorphisms": 168,
    "config": 74,
    "nodes": 455608,
    "branches": 1114857,
    "prunes": 666188,
    "found": null,
    "stop": false
  },
  {
    "a": 5,
    "N": 12,
    "automorphisms": 168,
    "config": 41,
    "nodes": 29474,
    "branches": 71743,
    "prunes": 42785,
    "found": null,
    "stop": false
  },
  {
    "a": 6,
    "N": 12,
    "automorphisms": 168,
    "config": 10,
    "nodes": 236,
    "branches": 658,
    "prunes": 435,
    "found": null,
    "stop": false
  },
  {
    "a": 7,
    "N": 12,
    "automorphisms": 168,
    "config": 1,
    "nodes": 4,
    "branches": 8,
    "prunes": 5,
    "found": null,
    "stop": false
  }
]
```

# 333-07: Fano prescribed triple detection exact unrestricted minimum 13
Dated 2026-12-24. Source-derived Fano from official NetworkX Heawood graph, same seven triples as 333-06. Close former unrestricted interval 10..13. Computer-assisted exact finite lower and raw graph upper, no world-first, runtime, or external claim. This is NOT ordinary Fano matroid representation or clique rank; exact scalar independent-set gluing observation interface. All source, previous theorem unchanged.

## Exact problem and original semantics
Boundary B={0..6}, k=7,r=4,m=3. Unknown G0=K_{7,4}, variant G_A by removing edges from one designated interior slot to A=B\C with |C|=3. A known context H should have relative optimum alpha(G_A glued H)−alpha(G0 glued H)=1 exactly on C in Fano line set T, else0 on all other triples. Min number n of H interior vertices, arbitrary simple graphs. Actual Fano T=[[0,1,5],[1,2,6],[0,2,3],[1,3,4],[2,4,5],[3,5,6],[0,4,6]], derived from source NetworkX v3.4.2 heawood_graph LCF(14,[5,-5],7), even labels point shore and odd neighborhoods as triples. Source blobs small.py acd2fbc7a34e16023253e15ffb6a156416e4ce83 and test_small.py 355d6d36af52d5525a560fb77eea5c51d89ab82b, archived 333-06. Every point3 lines, every pair unique line, every two lines intersect (direct exact). tau(T)>=3 since any two points meet only5 lines. Thus any valid context has independent boundary (each boundary edge must meet every detected complement triple). No assumption other than original allowed graphs.

From prior exact profile witness: h(S)=alpha(H allowed boundary S)−alpha(I), I=H\B. Response1 iff h(B)<=4 and h(B\C)=4, else0. With independent boundary, a=alpha(I), N(J) union of boundary neighbors, exact gate for every independent interior J is a−|J|+|N(J)|>=3. Detection line C iff max independent J has N(J)=C. Treat F as compatibility graph (complement of H interior): independent J in H = clique in F. All masks N(v) may be empty, singleton, multi. No shortcut omits empty, boundary, or scalar semantics.

## Hall representative lemma and exact α=3 subcase
For a detected line C, max clique J_C (size a) has N(J_C)=C. For any label subset L⊆C, delete from J_C all vertices whose neighborhood meets L, say d. Remaining independent set has N subset C\L. Gate gives a−(a−d)+|N_remaining|>=3 => d>=|L|. By Hall marriage theorem there exists a matching of every label in C to a distinct vertex of J_C adjacent to it. Stronger than just >=3 nonempty vertices. 
If a=3, every vertex of J_C nonempty and Hall bijection. For each C choose one such J_C, remove unused interior vertices and all compatibility edges not lying in any chosen clique. All chosen max cliques remain, a unchanged; all other cliques are a subset of original, gate valid and no new detection. Now each multi-label vertex is private to exactly one chosen line, since Fano lines intersect in at most1 point; singleton vertices may be shared. Use Hall bijection within each chosen line to relabel private multi masks as singleton of assigned label. Shared singletons already fixed by Hall, label matches consistent across lines. This does not invalidate gate/detection: each chosen triangle now has one singleton per distinct label; any clique containing a relabeled private vertex lies entirely in its unique triangle, so gate holds for its subsets and detection exactly that line; all other cliques unchanged. Therefore arbitrary context with a=3 reduces to singleton-only line split context on no more vertices. 
Each point has 3 incident line occurrences. Partition them into copies (Bell(3)=5 partitions); choose triangle per line on its assigned copies, compatibility graph union triangles. Every optimum in a3 subcase captured up to unused removal, no assumption only three labels original. A spurious triangle of labels not a Fano line exists iff at each of its three points the two corresponding pair-line occurrences share copy; no same-label compatibility edges. If no spurious triangle, no K4 because Fano linear; alpha=3, gate holds. Previous complete 5^7=78,125 partitions: min13, 308 assignments attain13; counts 13:308,14:3048,15:6958,16:6580,17:3381,18:1043,19:196,20:21,21:1. Thus all a3 contexts require>=13, not just previous restricted model. Hall itself general for arbitrary m-detection.

## Normal form for arbitrary a>=4; finite search complete
Suppose counterexample with n<13, choose minimum n. By weighted fractional witness bound with degree3, v7<=s+p/3, where s singleton vertex count, p vertices with N of size>=2, e empty. Each detection max J_C has >=3 nonempty vertices (delete all nonempty and apply gate); a singleton belongs possible lines at most3, multi mask belongs at most1. Thus (2/3)p+e<=n−7. 
Choose one maximum clique J_C for every Fano line. Remove any unused vertices, and compatibility edges not present in one of these cliques. Maintains a and desired detections; all cliques now originally valid, so no extra detections or gate failure. By min n, all vertices used. If empty vertex appears in all seven chosen cliques, it is universal in F after removal, because every vertex used in some clique. Remove it: max clique size a−1, every clique in remaining could add removed empty vertex before; gate a−1−|J|+|N(J)|>=3, and detections exact (chosen cliques shrink, any new max clique extends to old max, N unchanged). Contradicts minimal n. Thus no empty helper in all seven witnesses; each used at most6. Sum witness lengths 7a<=3s+p+6e=3n−2p+3e. From n≤12,e≤5 => 7a<=51, a≤7. From fractional bound n>=7. So only n7..12 and a4..7 needed, with a≥3 gate and a3 already eliminated. For n≤11, a≤6; n≤10, a≤5; n≤9, a≤4.
Every multi mask in chosen witness is contained in its line and cannot appear in another; hence exactly three pairs and line triple are its possible masks in that line. It is private. Singleton masks exactly one of7 labels, empties shared. Thus n configuration given by e,p,s and 7 singleton counts sum s. If label has no singleton, each of its 3 incident lines needs a private multi containing it; union of all missing-label incident lines must size<=p. These necessary inequalities are only safe pruning.

**Exact finite checker.** Enumerate e=0..n−7, p=0..floor(3(n−7−e)/2); s=n−e−p, keep 7a<=3s+p+6e. Enumerate all nonnegative singleton count vectors sum s satisfying missing-line budget. Compute all 7! label permutations, retain those permuting T (168 actual), canonicalize count vector under their action. This is exact because labels and T preserved; all contexts transform under such automorphism. Fixed singleton/empty vertices known. Recursively select one maximum witness per line, choosing subset of eligible fixed vertices (N subset line), plus q new private multi vertices (q<=remaining p) with masks any pair/triple subset line. Need size a, union exact line and at least3 nonempty. Ordering new masks nondecreasing only quotients permutations of identical-role private vertices. Equivalent fixed vertices with same mask + previously selected line-membership are interchangeable true twins; skip duplicate choices at same depth only. Add all pairwise compatibility edges of chosen witness. No other edges ever added, realizing normal form. Future cannot repair a currently forbidden clique: enumerate every clique of partial F and reject if size>a, or a−|J|+|N(J)|<3, or size=a and neighborhood size3 not in T. This includes empty clique, empty masks and mixed-label cliques. Larger N at max allowed (non-detection). At leaf all lines realized, actual alpha exactly a and gate checks exact set; no false acceptance. Require all n vertices used because min counterexample. Memo state = processed line bitmask + multiset of (boundary mask, chosen line-membership mask); determines entire compatibility graph up to relabeling (two vertices compatible iff share chosen line). Line selection chooses tightest eligible count, but every unprocessed line eventually considered, no omission. Safe remaining budget: for each unprocessed line C, count eligible fixed vertices cnt, eligible nonempty fixed non, union U, requires at least max(0,a−cnt,3−non,1[U!=C]) private new multi vertices. Sum over remaining lines <=remaining p, since private masks cannot participate in two lines. This is necessary only and safe. Exact enumeration fully explores all canonical states; arbitrary node cap never treated proof, capped partial config discarded and individually restarted.

## Complete finite outputs
Standalone code fixedSearch and resume variant, logs. Confirmed no solution in every necessary case. For n7,8 a4 no configs; n9 a4 3 configs,67 nodes,109 branches. n10 a4 13 configs,1385 nodes/2581 branches; a5 2 configs,7 nodes/11 branches. n11 a4 31 configs,28,837 nodes/59,300 branches; a5 11 configs,1438 nodes/2855 branches; a6 2 configs,7 nodes/11 branches. n12 a4 first run 400001 nodes yielded limit mid-config (65 visited, only64 completed). Resume skips exactly first64 fully completed log entries; redoes last unfinished config from scratch plus all remaining configs, 10 configs125,581 nodes/392,203 branches with stop=false. Union completed 74 unique configs, 455,608 nodes/1,114,857 branches/666,188 prunes (excluding partial effort), NO solution. n12 a5 41 configs29,474 nodes/71,743 branches; a6 10 configs236 nodes/658 branches; a7 1 config4 nodes/8 branches. All complete stop=false except original partial explicitly replaced. Independent separate canonical count enumerator confirms exact count orbit coverage: n12 a4 2182 raw count vectors→74 orbits, a5 998→41, a6 128→10, a7 1→1. All other scopes audited too. No unexamined config; data in separate logs. For n12 a4 unified standalone limit600000 above observed455608; root can replay rather than reuse partial logs.

Extra structural n10 proof (independent sanity): a>=4 and n=10 implies at most one missing singleton label, since two missing labels need private multi vertices in at least5 incident lines, p<=4. If one missing, sole possible p3,e1,s6,a4, all six singleton vertices unique, every line has only three possible nonempty vertices and needs all, so all six singleton vertices pairwise compatible (every pair in a line), contradiction a4. If all labels present d=s−7, d+p+e=3 and 7a<=3s+p+7e gives cases:
- p0,e0,d3: a4, duplicated labels must hit all lines, so three distinct duplicated points forming Fano line (any noncollinear triple misses a line). Four unique labels clique; any duplicated point lies two other lines, each with two distinct unique labels, both copies required, collectively compatible all four unique -> clique5.
- p0,e1,d2 / e2,d1 / e3,d0: unique singleton clique at least5/6/7 exceeds a upper4/5/6.
- p1,e0,d2: duplicate labels hit <=5 lines plus at most1 exceptional p line, so clean line eligible only3 vertices contradict a4.
- p1,e1,d1: unique labels6, at least3 clean lines avoiding duplicated label and exceptional line, union covers all 6 (each label other than duplicate lies2 lines not through duplicate). Empty must be compatible with all six; compatibility clique among unique >=4 (outside exceptional line ≥3 plus one inside), yields5>a4.
- p1,e2,d0: unique clique>=5; a=5, normal lines each must use both empties, compatible all seven singleton labels, contradiction.
- p2,e1,d0: among singleton labels, compatibility includes all pairs except possibly inside two exceptional Fano lines. There is clique>=4 (two line-exclusive labels + two outside their union); a4. Every normal line needs empty, union all points (3 lines each, ≤2 exceptional), empty + clique4 violates a4.
This supports n10 lower analytically, but exact finite replay covers all n7..12.

## Upper and independent raw MIS controls
13-vertex split witness from prior source and direct reconstruction partitions [[0,0,0],[0,0,0],[0,1,0],[0,1,0],[0,1,1],[0,1,1],[0,1,2]]. Separate raw direct checker NOT selected-clique gate algorithm: enumerate every subset of actual H interior (2^13), reject by raw H edges, gather boundary neighbor masks; for each exact selected boundary S⊆B compute maximum available interior size by scanning all independent subsets avoiding its neighbors; explicitly count eligible vertices of actual piece K_{7,4}/defect for same S, choose max. This is original gluing MIS, not normalized boundary profile or Hall/line witness algorithm. Upper witness raw α(I)=3,42 independent interior subsets, baseline7, all 35 complement triple optima relative counts: exactly seven target response1 and 28 response0. Independent raw branch alpha solver from earlier also checks36. 
Five negative one-copy merges of partition witness for labels2,3,4,5,6 yield actual 12-interior graphs; each raw checker gives extra false detections (counts10,8,9,10,9 rather than7). This demonstrates exact gate not just inclusion of desired lines. Hall-normalized a3 lower complete with no generic witness. All code/outputs archived, V8 isolate no native solver execution or runtime/speed claim. 
Result unrestricted minimum exactly13 for this actual finite Fano-derived detection family. This is computer-assisted exhaustive lower with typed normal form and independent raw upper. No firstness or public claim.


## Executable standalone proof replay
```javascript

function fixedSearch(T,N,a,limit){
 let D=new Set(T.map(C=>C.reduce((m,u)=>m|1<<u,0))),L=[...D],pop=x=>{let n=0;for(;x;x&=x-1)n++;return n},perms=[],pp=[],used=0;
 function perm(){if(pp.length===7){if(T.every(C=>D.has(C.reduce((m,u)=>m|1<<pp[u],0))))perms.push(pp.slice());return;}for(let u=0;u<7;u++)if(!(used>>u&1)){pp.push(u);used|=1<<u;perm();used^=1<<u;pp.pop();}}perm();
 let totals={a,N,automorphisms:perms.length,config:0,nodes:0,branches:0,prunes:0,found:null,stop:false},logs=[];
 for(let e=0;e<=N-7;e++)for(let p=0;p<=Math.floor(1.5*(N-7-e));p++){let s=N-p-e;if(3*s+p+6*e<7*a)continue; // optimal no universal empty
   let S=[],cfgs=[];
   function comp(i,left){if(i===7){if(left!==0)return;let missing=S.map((x,u)=>x?0:1<<u).reduce((a,b)=>a|b,0);if(L.filter(C=>C&missing).length>p)return;let v=S.join("");if(perms.some(P=>P.map(u=>S[u]).join("")<v))return;cfgs.push(S.slice());return;}for(let x=0;x<=left;x++){S.push(x);comp(i+1,left-x);S.pop();}}comp(0,s);
   for(let counts of cfgs){if(totals.stop)break;totals.config++;let V=[],adj=[],J=[],seen=new Set();for(let u=0;u<7;u++)for(let j=0;j<counts[u];j++)V.push({m:1<<u,lines:0});for(let j=0;j<e;j++)V.push({m:0,lines:0});let fixed=V.length;adj=Array(fixed).fill(0);
   let log={e,p,counts,nodes:0,branches:0,prunes:0};
   function bad(){function f(S,z,U){if(z>a||a-z+pop(U)<3||z===a&&pop(U)===3&&!D.has(U))return true;while(S){let b=S&-S,j=31-Math.clz32(b);S^=b;if(f(S&adj[j],z+1,U|V[j].m))return true;}return false;}return f((1<<V.length)-1,0,0);}
   function rec(done){if(totals.stop)return;if(++totals.nodes>limit){totals.stop=true;return;}log.nodes++;
      if(done===127){if(V.some(v=>v.lines===0))return;if(V.length!==N)return;totals.found={e,p,counts,V:V.map(x=>({...x})),J:J.map(x=>({...x,j:x.j.slice()})),adj:adj.slice()};totals.stop=true;return;}
      let remain=p-(V.length-fixed),rmin=0,best=-1,bestscore=1e9;
      for(let j=0;j<7;j++)if(!(done>>j&1)){let C=L[j],cnt=0,non=0,U=0;for(let u=0;u<fixed;u++)if((V[u].m&C)===V[u].m){cnt++;if(V[u].m){non++;U|=V[u].m;}}
        let d=Math.max(0,a-cnt,3-non,U===C?0:1);rmin+=d;let score=cnt*4-d*10;if(score<bestscore){bestscore=score;best=j;}}
      if(rmin>remain){totals.prunes++;log.prunes++;return;}
      let key=done+"|"+V.map(o=>o.m+":"+o.lines).sort().join(",");if(seen.has(key))return;seen.add(key);
      let i=best,C=L[i],eligible=Array.from({length:fixed},(_,j)=>j).filter(j=>(V[j].m&C)===V[j].m).sort((a,b)=>V[a].m-V[b].m||V[a].lines-V[b].lines),chosen=[],newm=[];let allowed=[];for(let m=C;m;m=(m-1)&C)if(pop(m)>=2)allowed.push(m);allowed.sort((a,b)=>a-b);
      function finish(U,non){if(U!==C||non<3)return;totals.branches++;log.branches++;let old=adj.slice(),v0=V.length;for(let m of newm){chosen.push(V.length);V.push({m,lines:0});adj.push(0);}for(let j of chosen)for(let h of chosen)if(j!==h)adj[j]|=1<<h;
         if(!bad()){for(let j of chosen)V[j].lines|=1<<i;J.push({i,j:chosen.slice()});rec(done|1<<i);J.pop();for(let j of chosen)V[j].lines^=1<<i;}else{totals.prunes++;log.prunes++;}
         chosen.length-=newm.length;V.length=v0;adj=old;}
      function fillNew(lo,left,U,non){if(totals.stop)return;if(left===0){finish(U,non);return;}for(let j=lo;j<allowed.length;j++){newm.push(allowed[j]);fillNew(j,left-1,U|allowed[j],non+1);newm.pop();if(totals.stop)return;}}
      function fillKnown(start,left,U,non,q){if(totals.stop)return;if(left===0){fillNew(0,q,U,non);return;}let prior="";for(let i=start;i<=eligible.length-left;i++){let j=eligible[i],type=V[j].m+":"+V[j].lines;if(type===prior)continue;prior=type;chosen.push(j);fillKnown(i+1,left-1,U|V[j].m,non+(V[j].m!==0),q);chosen.pop();if(totals.stop)return;}}
      for(let q=0;q<=Math.min(remain,a);q++){if(eligible.length<a-q)continue;fillKnown(0,a-q,0,0,q);if(totals.stop)return;}
   }
   rec(0);logs.push(log);
   }
 }
 return {totals,logs};
}
function triples(k){let T=[];for(let i=0;i<k;i++)for(let j=i+1;j<k;j++)for(let h=j+1;h<k;h++)T.push([i,j,h]);return T;}
function edgeList(adj){let E=[];for(let i=0;i<adj.length;i++)for(let j of adj[i])if(i<j)E.push([i,j]);return E.sort((a,b)=>a[0]-b[0]||a[1]-b[1]);}
function starHypergraph(adj){let E=edgeList(adj),T=adj.map((_,v)=>E.map((e,i)=>e.includes(v)?i:-1).filter(i=>i>=0));let k=E.length;return {k,E,T};}
function singletonTripleContext(k,T){let F=new Set();for(let C of T)for(let i=0;i<C.length;i++)for(let j=i+1;j<C.length;j++)F.add(Math.min(C[i],C[j])+","+Math.max(C[i],C[j]));let E=[];for(let i=0;i<k;i++){E.push([i,k+i]);for(let j=0;j<i;j++)if(!F.has(j+","+i))E.push([k+j,k+i]);}return {k,n:2*k,edges:E};}
function checkTriple(k,T,H,expect=true){let S=new Set(T.map(x=>x.slice().sort((a,b)=>a-b).join(","))),a=alphaRaw(glue(piece(k,k-3),H)),nodes=a.nodes,det=[],deltas={};for(let C of triples(k)){let mask=C.reduce((v,i)=>v|1<<i,0),G=piece(k,k-3,((1<<k)-1)^mask),b=alphaRaw(glue(G,H));nodes+=b.nodes;let d=b.value-a.value;deltas[d]=(deltas[d]||0)+1;if(expect&&d!==+S.has(C.join(",")))throw Error("triple raw mismatch");if(d===1)det.push(C);}return {k,targets:T.length,nInt:H.n-k,edges:H.edges.length,baseline:a.value,det,nodes,checks:1+k*(k-1)*(k-2)/6,deltas,H};}

function rawDirect(H,T){let k=7,r=4,n=H.n-k,adj=Array(n).fill(0),N=Array(n).fill(0),B_adj=Array(k).fill(0);for(let [u,v] of H.edges){if(u>=k&&v>=k){adj[u-k]|=1<<(v-k);adj[v-k]|=1<<(u-k);}else if(u<k&&v<k){B_adj[u]|=1<<v;B_adj[v]|=1<<u;}else {if(u>=k)[u,v]=[v,u];N[v-k]|=1<<u;}}
 let pop=x=>{let z=0;for(;x;x&=x-1)z++;return z},ind=[];for(let I=0;I<1<<n;I++){let ok=true,U=0;for(let j=0;j<n;j++)if(I>>j&1){if(I&adj[j]){ok=false;break;}U|=N[j];}if(ok)ind.push([I,U,pop(I)]);}let val=[];for(let S=0;S<1<<k;S++){let ok=true;for(let j=0;j<k;j++)if(S>>j&1&&S&B_adj[j])ok=false;val[S]=ok?Math.max(...ind.filter(([,U])=>!(S&U)).map(([,U,z])=>z)):-1000;}
 function optimum(C=null){let A=C===null?null:127^C;let b=-1;for(let S=0;S<128;S++){let other=0;for(let j=0;j<r;j++){let N=(A!==null&&j===r-1)?127^A:127;if(!(N&S))other++;}b=Math.max(b,pop(S)+val[S]+other);}return b;}
 let base=optimum(),det=[],delta={};for(let C of triples(k)){let mask=C.reduce((a,u)=>a|1<<u,0),d=optimum(mask)-base;delta[d]=(delta[d]||0)+1;if(d===1)det.push(C);}return {n,alphaInterior:Math.max(...ind.map(x=>x[2])),numIndependent:ind.length,base,det,delta,exact:T.every(C=>det.some(x=>x.join(",")===C.join(",")))&&det.length===T.length};
}
function buildSplit(T,w){let k=7,inc=Array.from({length:k},(_,u)=>T.map((C,j)=>C.includes(u)?j:-1).filter(j=>j>=0)),V=[],look=[];for(let u=0;u<k;u++){let ids=[];for(let b=0;b<=Math.max(...w[u]);b++){ids.push(V.length);V.push(u);}look.push(ids);}let F=new Set();for(let [j,C] of T.entries()){let v=C.map(u=>look[u][w[u][inc[u].indexOf(j)]]).sort((a,b)=>a-b);for(let i=0;i<3;i++)for(let h=i+1;h<3;h++)F.add(v[i]+","+v[h]);}let E=[];for(let i=0;i<V.length;i++){E.push([V[i],k+i]);for(let j=0;j<i;j++)if(!F.has(j+","+i))E.push([k+j,k+i]);}return {k,n:k+V.length,edges:E};}

const T=[[0,1,5],[1,2,6],[0,2,3],[1,3,4],[2,4,5],[3,5,6],[0,4,6]], expectedUpper=[[0,0,0],[0,0,0],[0,1,0],[0,1,0],[0,1,1],[0,1,1],[0,1,2]];
let inc=Array.from({length:7},(_,u)=>T.map((C,j)=>C.includes(u)?j:-1).filter(j=>j>=0)),pair=new Map();for(let [j,C] of T.entries())for(let a=0;a<3;a++)for(let b=a+1;b<3;b++)pair.set(C[a]+","+C[b],j);let extra=triples(7).filter(C=>!T.some(Q=>Q.join(",")===C.join(","))).map(([u,v,w])=>[[u,inc[u].indexOf(pair.get(u+","+v)),inc[u].indexOf(pair.get(u+","+w))],[v,inc[v].indexOf(pair.get(u+","+v)),inc[v].indexOf(pair.get(v+","+w))],[w,inc[w].indexOf(pair.get(u+","+w)),inc[w].indexOf(pair.get(v+","+w))]]);
let parts=[[0,0,0],[0,0,1],[0,1,0],[0,1,1],[0,1,2]],chosen=[],best=99,hist={},exam=0;function split(i,n){if(i===7){exam++;if(extra.some(X=>X.every(([u,b,c])=>chosen[u][b]===chosen[u][c])))return;hist[n]=(hist[n]||0)+1;best=Math.min(best,n);return;}for(let p of parts){chosen.push(p);split(i+1,n+1+Math.max(...p));chosen.pop();}}split(0,0);if(best!==13||exam!==78125)throw Error("α3 result");console.log(JSON.stringify({split:{exam,best,hist}}));
const H=buildSplit(T,expectedUpper),upper=rawDirect(H,T);if(!upper.exact||upper.n!==13)throw Error("upper");console.log(JSON.stringify({upper}));for(let u=0;u<7;u++)if(Math.max(...expectedUpper[u])>=1){let w=expectedUpper.map(x=>x.slice()),m=Math.max(...w[u]);w[u]=w[u].map(x=>x===m?m-1:x);let z=rawDirect(buildSplit(T,w),T);if(z.exact||z.n!==12)throw Error("mutation");console.log(JSON.stringify({mutation:u,det:z.det.length}));}
for(let N=7;N<=12;N++)for(let a=4;a<=Math.floor((3*N+3*(N-7))/7);a++){let z=fixedSearch(T,N,a,600000);if(z.totals.stop||z.totals.found)throw Error("not certified: "+JSON.stringify(z.totals));console.log(JSON.stringify(z.totals));}

```
