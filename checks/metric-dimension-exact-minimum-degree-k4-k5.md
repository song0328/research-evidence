# Exact maximum minimum degree for metric dimensions four and five

**Scope:** Exact for k=4,5 only. Universal upper bound prior; no all-k claim or historical priority.

**Prior-work review (27 December 2026):** Geneson–Tsai §9 records the conjectured upper sharpness and matching constructions through k3; the verified constructions at k4,5 address remaining specific dimensions, not all k. Primary source: https://arxiv.org/pdf/2502.02731.

# Metric dimension extremal minimum degree, two exact new dimensions
Primary source Geneson–Tsai https://arxiv.org/pdf/2502.02731 §9 lines1299–1304 explicitly asks maximum possible minimum degree at fixed metric dimension k and reports matching examples only k≤3; prior Geneson–Kaustav–Labelle https://arxiv.org/abs/2008.13302 and MIT program account https://math.mit.edu/research/highschool/primes/materials/Etingof-Geneson-Gerovitch-CrowdMath.pdf p7 explicitly give upper 3^{k−1}, conjectured sharp and mention generalized rhombic dodecahedra. The superscript extraction in some search results is ambiguous; correct exponent k−1, NOT 3^k−1. No priority claim or all-k result; recent targeted search found no other k4/5 solution. Prior lattice distance-vector construction credited. New core-and-descent certificate exact k4,5.
Definitions: resolving set of graph is set of landmarks such that distance vector determines each vertex. Metric dimension minimum size. If S is size j resolving set and s∈S, every neighbor has s coordinate1, each other distance coordinate among d(s,t)−1,d(s,t),d(s,t)+1. Distinct vectors => degree(s)≤3^{j−1}, hence min degree δ≤3^{j−1}.
General certificate lemma: Let X finite subset of [0,M]^k∩Z^k containing landmarks l_i=(D,...,D,0,D,...,D), and obeying |x_i−x_j|≤D, x_i+x_j≥D for all distinct i,j. Connect x,y distinct if |x_i−y_i|≤1 for all i. Suppose each x has ≥3^{k−1} neighbors and for each positive x_i has a neighbor with coordinate i exactly x_i−1. Induct coordinate decrease to vertex with x_i=0, necessarily l_i by feasibility inequalities. Path length x_i gives d(x,l_i)≤x_i, while each edge changes coord by at most1, gives ≥. Thus metric resolving dimension≤k, connectedness by path to l_1. Degree lower and universal upper force dimension exactly k and δ=3^{k−1}. 
To construct X, use full feasible lattice pool and iteratively remove vertices of degree <3^{k−1}, i.e. graph core. Symmetry under coordinate permutations compresses graph into orbits (histogram c_0,..,c_M). For orbit c, representative x is sorted list with c_j copies j. Compute degree via all ternary offset vectors {−1,0,1}^k excluding zero whose shifted vector remains allowed histogram; count exact multiplicity, not just adjacent orbits. Also mark if each positive coordinate can descend. These checks on each representative imply all vertices checks by permutation symmetry. Core computation may retain land but fail coordinate descent, so check separately; k5 D3 M5 exact negative core empty. 
Actual:
[
  {
    "k": 4,
    "D": 3,
    "M": 5,
    "n": 325,
    "edges": 7049,
    "md": 27,
    "orbits": 39,
    "checks": 2688,
    "desc": 155
  },
  {
    "k": 5,
    "D": 5,
    "M": 8,
    "n": 9630,
    "edges": 729849,
    "md": 81,
    "orbits": 276,
    "checks": 60069,
    "desc": 1379
  }
]
For k4 D3 M5, full feasible pool368, core325, 39 retained/46 orbit types, one simultaneous deletion round. Independent direct vertex BFS all1300 distance coordinates pass. For k5 D5 M8, full feasible orbit338, core276 after five rounds, direct vertex adjacency 9630 vertices, 729849 edges, min degree81, five BFS traversals and all 48150 coordinates equal, zero failures. Direct ternary shift independent orbit verification also passed, count 60069 in-box nonzero shifts and 1379 positive-coordinate descent tests at orbit reps. Exact certificate companion -orbits.json. 
General proof remains open for k≥6; one expensive bounded run attempted and terminated without claim. No further sweep. 
Replay certificate (takes retained T as histograms):
function verify(k,D,M,T){
 let S=new Set(T.map(c=>c.join(","))),fac=n=>{let r=1;for(let i=2;i<=n;i++)r*=i;return r},n=0,E2=0,md=Infinity;
 let l=Array(M+1).fill(0);l[0]=1;l[D]=k-1;if(!S.has(l.join(",")))throw Error("landmark");
 for(let t of T){let a=t.flatMap((n,i)=>Array(n).fill(i));if(a.length!==k||a.some((v,i)=>a.slice(i+1).some(w=>w-v>D||w+v<D)))throw Error("feasible");
 let mult=fac(k)/t.reduce((r,c)=>r*fac(c),1),d=0,down=Array(k).fill(false);n+=mult;
 for(let mask=0;mask<3**k;mask++){let q=mask,b=a.map(v=>{let r=v+(q%3)-1;q=Math.floor(q/3);return r});if(b.some(v=>v<0||v>M)||b.every((v,i)=>v===a[i]))continue;
 let ct=Array(M+1).fill(0);b.forEach(v=>ct[v]++);if(!S.has(ct.join(",")))continue;d++;for(let i=0;i<k;i++)if(b[i]===a[i]-1)down[i]=true}
 if(d<3**(k-1)||down.some((v,i)=>!v&&a[i]>0))throw Error("bad");md=Math.min(md,d);E2+=mult*d}
 return {k,D,M,n,edges:E2/2,md};
}
Exact finite controls use the stated implementations. Strong direct baseline full materialized graph with adjacency, BFS ties and independently confirms certificate; symmetry quotient avoids constructing full graph for proof replay but claim not runtime superiority.
