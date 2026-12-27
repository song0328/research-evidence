# Strict degree–betweenness rank bound for bicyclic graphs with leaves

## Scope and source
Mostafa Mohamed Samy Mostafa, [A Cyclomatic Phase Transition for Degree–Betweenness Rank Inversion in Connected Graphs](https://arxiv.org/abs/2612.25511), v1, 3 December 2026, §6 Problem 3, asks whether the triangle dumbbell uniquely minimizes Goodman–Kruskal gamma among connected simple bicyclic graphs of order n≥10. An existing [machine-checked leafless result](https://the-omega-institute.github.io/trureturing-mdbook/Blueprint/D5/S3/Combinatorics/Graph/Betweenness/BicyclicDumbbell/Leafless/LeaflessIsomorphism.html) establishes its bound and equality characterization for leafless graphs. We credit and use that result; our additional result is the strict inequality for all graphs having at least one leaf. The original paper proves the formula for the dumbbell and the finite n=10 case. No historical priority or peer review is asserted.

Gamma=(C−D)/(C+D) where C,D count unordered pairs strictly concordant/discordant in degree and the usual unnormalized shortest-path betweenness. All graphs finite, simple, connected, unweighted with n+1 edges.

## Theorem (all leaf-containing connected simple bicyclic graphs)
For every such G, n>=10, at least one leaf, gamma(G)>(10-n)/(n-2). Combining with prior exact leafless theorem gives full Q3 affirmative, unique up to graph isomorphism. Computer-assisted finite portion, analytical bound for n>=17 and all ordinary degree cases.

Proof: let L=number degree1, H=number degree>=3, Z=n-L-H degree2. Handshaking sum_v(deg(v)-2)=2 implies sum_{deg>=3}(deg-2)=L+2, so 1<=H<=L+2, also H<=n-L. Every leaf has zero betweenness. A connected graph vertex has zero betweenness iff simplicial (neighbors form a clique): nonadjacent neighbors give a shortest length-two path through it; conversely any path through simplicial vertex can shortcut. A simplicial vertex of degree>=3 would give K4, which has cycle rank3, impossible in bicycle (cycle space of a subgraph injects into that of ambient graph). Thus all H hubs have positive betweenness. Let S count zero-betweenness degree-two vertices, 0<=S<=Z. Leaf pairs with all positive nonleaves contribute L(n-L-S) concordances; zero degree-two vs hub contributes SH other concordances. No leaf pair can be discordant; no zero degree-two vs hub can be discordant; equal degree-two pairs tie. Thus
C >= L(n-L-S)+SH;
D <= H(Z-S)+binom(H,2).
Since L,H>=1, C>0. Gamma>(10-n)/(n-2) iff W=(n-6)C-4D>0. Lower bound W is affine in S on [0,Z]. At endpoint S=Z it is H[(n-6)(n-H)-2(H-1)]>0 since H<=min(L+2,n-L)<=(n+2)/2, n>=10 implying (n-6)(n-H)>2(H-1). Hence it suffices that the other endpoint S=0 margin positive:
W0=(n-6)L(n-L)-4[H(n-L-H)+binom(H,2)].
CRITICAL: a naive assertion all nonleaves positive is false; this affine endpoint argument repairs it. Negative control two triangles sharing hub with 5 extra direct leaves at hub (n10): L5,H1,S4,C9,D0, naive C>=L(n-L)=25 false; corrected bound exact9.

Write C0=L(n-L), D0=H(n-L)-H(H+1)/2. For L>=2, D0/C0 < H/L <= (L+2)/L <=2. Then W0>0 for n>=14. For L=1, H<=3; D0/C0 <=3-6/(n-1) since expression increasing in H=1,2,3. For n17, 3-6/16=2.625<2.75=(17-6)/4; n>=18 gives strictly <3<=(n-6)/4. Thus every n>=17 done. For n10..16 exact integer table of all 1<=L<n and 1<=H<=min(L+2,n-L) reveals ONLY 15 triples with W0<=0, listed below. All have L<=2, H<=4. All others proven strict. Enumerate only these fifteen finite cases with complete kernel reduction.

## Complete finite coverage method 1
Suppress each degree-two chain in a connected leaf-containing simple graph, retaining labeled L leaves, H hubs. A chain may have both endpoints same hub (loop); distinct chains may share endpoints (parallel). Degree-two component cannot be separate cycle by connectivity. Kernel multigraph connected on K=L+H<=6 vertices with degrees 1 for leaves, >=3 for hubs and total excess L+2, hence edges K+1. Enumerate each nondecreasing hub degree sequence satisfying excess; all assignments up to relabel. Enumerate all nonnegative integer multiplicities for i<=j pair, loops count twice, respecting each degree sum; discard disconnected. Keep lexicographically minimum adjacency upper triangle under permutations preserving degrees; ensures at least one kernel in every isomorphism orbit. For each kernel distribute exactly n-K internal degree-two vertices among edges; loop requires at least2 subdivisions for a simple cycle of length>=3; parallel edges at most one unsubdivided, equivalent to sorted internal-subdivision lengths with later lengths>=1. All reconstructed graphs simple, connected, n vertices, m=n+1, every graph represented. Duplicate expansions harmless. Compute distances and shortest path counts by BFS from each source. For each unordered s,t and interior v with d(s,v)+d(v,t)=d(s,t), add shortest-count(s,v)*shortest-count(v,t)/shortest-count(s,t). Use integer scaled by12: any two fixed-end simple paths have edge-set difference in cycle space; injection into space of dimension2 gives at most4 simple paths, hence geodesic denominator 1,2,3,4 divides12. Compute C,D literally. All margins positive.

n | L | H | kernels | expansions | min W
10 | 1 | 2 | 3 | 71 | 32
10 | 1 | 3 | 3 | 148 | 4
10 | 2 | 3 | 12 | 455 | 52
10 | 2 | 4 | 9 | 436 | 28
11 | 1 | 2 | 3 | 110 | 44
11 | 1 | 3 | 3 | 258 | 10
11 | 2 | 4 | 9 | 1062 | 40
12 | 1 | 2 | 3 | 161 | 58
12 | 1 | 3 | 3 | 422 | 18
12 | 2 | 4 | 9 | 2313 | 56
13 | 1 | 2 | 3 | 226 | 74
13 | 1 | 3 | 3 | 655 | 28
14 | 1 | 3 | 3 | 975 | 40
15 | 1 | 3 | 3 | 1401 | 54
16 | 1 | 3 | 3 | 1955 | 70
Total 10648 expansions. Minimum W=4 at n10,L1,H3, kernel edges [[0,3],[1,2],[1,2],[1,3],[2,3]], subdivisions [5,0,1,0,0]; C13,D12; scaled scores [0,42,42,216,96,168,216,240,240,0]. Note not isomorph census; exhaustive possibly repeated labeled representations, intentional.

## Independent finite coverage method 2
Prune leaves recursively to 2-core, a connected leafless bicycle because leaf deletion preserves cycle rank and connectivity. Classify cores by degree surplus2: all degree2 except one degree4 (figure-eight two cycles sharing hub), or two degree3 (theta three paths, or dumbbell two cycles with connecting path). This classical classification follows by suppressing degree-two chains, yielding either one vertex with two loops, or two vertices with three parallel edges, or one loop each plus bridge. Enumerate all path/cycle lengths satisfying simplicity (cycles>=3; theta at most one length1) and core size<n. Remaining forest of rooted off-core trees, each rooted at unique core vertex (otherwise would add cycle). With L1 it is a single pendant path. With L2 either two pendant paths independently attached to possibly same core vertex, or a positive common stem from one core vertex then two paths to leaves (including all length allocations). Generate all such attachments and keep only exceptional triples using W0 test. Independently compute betweenness by BFS distances then literal enumeration of all shortest paths between each unordered pair, summing the 12-scaled scores of each interior vertex divided by number paths. Total13112 expansions; exact same minima for all15 triples. Counts by n: [1599,1666,3244,1228,1231,1747,2397]. Both methods exact integer arithmetic with maximum small values, no floating score ties, no native executable claimed. 
Combining prior leafless proof and repaired analytic leaf lower + complete finite proof gives full global unique minimizer for every n>=10. The leafless theorem is imported with attribution; the additional proof covers all leaf-containing cases including the exact finite checks. No historical priority or peer-review claim.

## Reproduction code

### 2-core attachment checker
Run as a standalone Node.js file:
```javascript
console.log(JSON.stringify((function(){

function score(adj){let n=adj.length,sc=Array(n).fill(0);for(let s=0;s<n;s++){let dist=Array(n).fill(-1),Q=[s];dist[s]=0;for(let i=0;i<Q.length;i++)for(let y of adj[Q[i]])if(dist[y]<0){dist[y]=dist[Q[i]]+1;Q.push(y)}if(Q.length!==n)throw 'bad graph';for(let t=s+1;t<n;t++){let paths=[];function dfs(x,p){if(x===t){paths.push(p.slice());return}if(dist[x]>=dist[t])return;for(let y of adj[x])if(dist[y]===dist[x]+1){p.push(y);dfs(y,p);p.pop()}}dfs(s,[s]);if(!paths.length||12%paths.length)throw 'paths';for(let p of paths)for(let v of p.slice(1,-1))sc[v]+=12/paths.length}}let C=0,D=0;for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){let sign=(adj[i].length-adj[j].length)*(sc[i]-sc[j]);if(sign>0)C++;if(sign<0)D++}return {C,D,sc}}
function core(type,a,b,c){let adj=Array.from({length:type==='fig'?1:2},()=>[]);function edge(x,y){if(x===y||adj[x].includes(y))throw 'bad edge';adj[x].push(y);adj[y].push(x)}function path(x,y,l){let cur=x;for(let i=1;i<l;i++){let k=adj.length;adj.push([]);edge(cur,k);cur=k}edge(cur,y)}if(type==='theta'){path(0,1,a);path(0,1,b);path(0,1,c)}else if(type==='fig'){path(0,0,a);path(0,0,b)}else{path(0,0,a);path(1,1,b);path(0,1,c)}return adj}
let rows=[],total=0;for(let n=10;n<=16;n++){let counts={};function test(A,L,H){let C0=L*(n-L),D0=H*(n-L-H)+H*(H-1)/2;if(C0*(n-6)>4*D0)return;let idx=L+','+H;if(!counts[idx])counts[idx]=[0,Infinity];let z=score(A),mar=(n-6)*z.C-4*z.D;counts[idx][0]++;counts[idx][1]=Math.min(counts[idx][1],mar);total++;if(mar<=0)throw [n,L,H,z,A]}
function attach(A){let k=A.length,d=n-k;if(d<1)return;function build(chains,L){let B=A.map(x=>x.slice());for(let [root,len] of chains){for(let i=0;i<len;i++){let j=B.length;B.push([root]);B[root].push(j);root=j}}if(B.length!==n)throw 'n';let H=B.filter(x=>x.length>=3).length;if(B.filter(x=>x.length===1).length!==L)throw 'L';test(B,L,H)}for(let i=0;i<k;i++)build([[i,d]],1);if(d<2)return;for(let i=0;i<k;i++)for(let j=i;j<k;j++)for(let a=1;a<d;a++)if(i!==j||a<=d-a)build([[i,a],[j,d-a]],2);for(let i=0;i<k;i++)for(let stem=1;stem<=d-2;stem++)for(let a=1;2*a<=d-stem;a++)build([[i,stem],[k+stem-1,a],[k+stem-1,d-stem-a]],2)}
for(let a=1;a<=n;a++)for(let b=Math.max(a,2);b<=n;b++)for(let c=b;c<=n;c++)if(a+b+c-1<n)attach(core('theta',a,b,c));
for(let a=3;a<=n;a++)for(let b=a;b<=n;b++){if(a+b-1<n)attach(core('fig',a,b,0));for(let c=1;c<=n;c++)if(a+b+c-1<n)attach(core('barbell',a,b,c))}
rows.push({n,counts})}return {total,rows}

})(),null,2));
```

### Kernel expansion checker
Run as a standalone Node.js file:
```javascript
console.log(JSON.stringify((function(){

function checkGraph(adj){let n=adj.length,ds=[],ns=[];for(let s=0;s<n;s++){let d=Array(n).fill(-1),w=Array(n).fill(0),Q=[s];d[s]=0;w[s]=1;for(let i=0;i<Q.length;i++){let x=Q[i];for(let y of adj[x]){if(d[y]<0){d[y]=d[x]+1;Q.push(y)}if(d[y]===d[x]+1)w[y]+=w[x]}}if(Q.length!==n)throw 'disconnect';ds.push(d);ns.push(w)}let sc=Array(n).fill(0),C=0,D=0;for(let s=0;s<n;s++)for(let t=s+1;t<n;t++){let div=ns[s][t];if(12%div)throw 'path count';let m=12/div;for(let v=0;v<n;v++)if(v!==s&&v!==t&&ds[s][v]+ds[v][t]===ds[s][t])sc[v]+=m*ns[s][v]*ns[v][t]}for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){let sign=(adj[i].length-adj[j].length)*(sc[i]-sc[j]);if(sign>0)C++;if(sign<0)D++}return {C,D,sc}}
let cases=[];for(let n=10;n<=16;n++)for(let L=1;L<n;L++)for(let H=1;H<=Math.min(L+2,n-L);H++){let C=L*(n-L),D=H*(n-L-H)+H*(H-1)/2;if(C*(n-6)<=4*D)cases.push([n,L,H])}
let total=0,rows=[],allMin=Infinity;
for(let [n,L,H] of cases){let K=L+H,ex=L+2-H,deg=Array(L).fill(1).concat(Array(H).fill(3));let degreeSeqs=[];function expand(i,left){if(i===K){if(!left)degreeSeqs.push(deg.slice());return}for(let a=0;a<=left;a++){deg[i]=3+a;if(i===L||deg[i]>=deg[i-1])expand(i+1,left-a)}}expand(L,ex);
let kernels=0,graphs=0,min=Infinity,best=null;for(let dd of degreeSeqs){let pairs=[];for(let i=0;i<K;i++)for(let j=i;j<K;j++)pairs.push([i,j]);let remaining=dd.slice(),edges=[],perm=[];
function permute(a,used){if(a.length===K){perm.push(a.slice());return}let i=a.length;for(let j=0;j<K;j++)if(!used[j]&&dd[j]===dd[i]){used[j]=true;a.push(j);permute(a,used);a.pop();used[j]=false}}permute([],[]);
function recurse(t){if(t===pairs.length){if(remaining.some(v=>v!==0))return;let mat=Array.from({length:K},()=>Array(K).fill(0));for(let [a,b]of edges){mat[a][b]++;if(a!==b)mat[b][a]++}
for(let p of perm){let reject=false;for(let [i,j] of pairs){let d=mat[p[i]][p[j]]-mat[i][j];if(d){reject=d<0;break}}if(reject)return}
let visited=new Set([0]),Q=[0];for(let i=0;i<Q.length;i++)for(let j=0;j<K;j++)if(mat[Q[i]][j]&&!visited.has(j)){visited.add(j);Q.push(j)}if(visited.size!==K)return;
kernels++;let lengths=Array(edges.length).fill(0);
function subdiv(e,left){if(e===edges.length){if(left!==0)return;let adj=Array.from({length:n},()=>[]),v=K;function add(a,b){if(a===b||adj[a].includes(b))throw 'nonsimple';adj[a].push(b);adj[b].push(a)}for(let i=0;i<edges.length;i++){let [a,b]=edges[i],cur=a;for(let j=0;j<lengths[i];j++){add(cur,v);cur=v++}add(cur,b)}if(v!==n)throw 'size';graphs++;let z=checkGraph(adj),margin=(n-6)*z.C-4*z.D;if(margin<min){min=margin;best={edges:edges.slice(),lengths:lengths.slice(),C:z.C,D:z.D,sc:z.sc}}if(margin<=0)throw [n,L,H,best];return}
let [a,b]=edges[e],lo=a===b?2:0;if(e>0&&edges[e-1][0]===a&&edges[e-1][1]===b)lo=Math.max(lo,lengths[e-1]||1);for(let k=lo;k<=left;k++){lengths[e]=k;subdiv(e+1,left-k)}}subdiv(0,n-K);return}
let [a,b]=pairs[t],m=a===b?Math.floor(remaining[a]/2):Math.min(remaining[a],remaining[b]);for(let k=0;k<=m;k++){remaining[a]-=k;remaining[b]-=k;for(let j=0;j<k;j++)edges.push([a,b]);if((t+1===pairs.length||pairs[t+1][0]!==a)&&remaining[a]!==0){}else recurse(t+1);for(let j=0;j<k;j++)edges.pop();remaining[a]+=k;remaining[b]+=k}}recurse(0)
}rows.push({n,L,H,kernels,graphs,min,best});total+=graphs;allMin=Math.min(allMin,min)}
return {total,allMin,rows}

})(),null,2));
```
