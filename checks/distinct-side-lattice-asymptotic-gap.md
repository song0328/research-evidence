# Distinct-side-length lattice polygons: strict asymptotic gap and ratio below two

## Sources and scope
Recent MO 519868 "Smallest convex lattice n-gon with all side lengths different?", Dec 20 2026, https://mathoverflow.net/questions/519868/smallest-convex-lattice-n-gon-with-all-side-lengths-different . Ordinary minimum A(n), distinct-side-length minimum B(n). Author observes the equivalence under integer shear to forbidding equal opposite edge vectors, conjectures ratio around 2 and asks existence of limit and strict gap from ordinary constant. Fedor Petrov comments that the ratio should be below2 because unequal opposite multiples can be efficient. We prove both strict gap and strict ratio below2, but not convergence or exact ratio.
Prior: I. Bárány & N. Tokushige, Combinatorica24 (2004),171–185, DOI10.1007/s00493-004-0012-0, https://citeseerx.ist.psu.edu/document?doi=092edc7e893305a0aa245f263463fb17351dcfb5&repid=rep1&type=pdf , Thm1 A(n)/n³→c>0, disk upper c≤1/54. The value .0185067 is only numerical conjecture (their p.172 and §7), NOT an established lower bound. Extra primitive direction lower used below is a new refinement of Stephan Wagner, "An elementary proof of an inequality for convex lattice polygons," https://www.math.tugraz.at/~wagner/polygons.pdf, Simpson lemma and Thm1 c≥1/72. Wagner's final remark explicitly suggests p=3 and larger primes but says a combined argument unclear; this is the exact gap the determinant packing below addresses. Classical Rogers–Shephard difference body inequality area(P−P)≤6 area(P), Rogers & Shephard, Archiv Math8(1957),220–233, and Brunn–Minkowski are credited; the latter classical also appears in source §3 geometric analysis. Current targeted literature review (2026-12-27): the MathOverflow question remains without a posted answer in the inspected page; Petrov's comment predicts a ratio below two. Wagner explicitly discusses the prime-three extension and the difficulty of combining primes. The bound c≥3/202 is an elementary refinement of Wagner, not a claim to beat all prior bounds. Historical priority is unconfirmed.

## Main theorem
Let c=lim A(n)/n³. Then
c≥3/202;
liminf B(n)/n³≥(16/15)c;
limsup B(n)/n³≤4/135;
and therefore
16/15 ≤ liminf B(n)/A(n) ≤ limsup B(n)/A(n) ≤ 808/405 < 2.
The last strict bound uses rigorous c≥3/202, not the conjectural approximate c. If c≈0.0185067, our upper ratio would be ≈1.601, but this is not asserted rigorously.

## Part A. Lower gap for B, via difference body decomposition
Let P be any strict convex lattice n-gon with all side lengths distinct, or more generally no equal opposite edge vectors. On each oriented ray there is at most one edge. Let p be the number of unoriented parallel direction classes containing both opposite rays; there are n−p unoriented classes total. Choose primitive integer vector v_i along each class. The difference body D=P−P is centrally symmetric, and its two opposite edges in each class are ±c_i v_i, with c_i the sum of the positive integer multiples of P-edges in that class. (Minkowski addition combines co-directed edges by addition, and preserves union of edge directions.) For one-edge classes c_i≥1. For paired classes two integer multipliers differ, so c_i≥1+2=3.
D is (up to translation) the zonotope Σ_i[0,c_i v_i]. Let D0=Σ_all i[0,v_i] and D1=Σ_paired i[0,v_i]. Then D=D0+2D1+E up to translation, where E is a zonotope of nonnegative residual multiples. D0 has exactly 2(n−p) lattice vertices, D1 exactly2p for p≥2 because all generators pairwise nonparallel and span2D. For p<2 take area(D1)=0 and set A(0)=A(2)=0 for lower-bound notation. Adding E cannot reduce area, Brunn–Minkowski yields
sqrt(area D) ≥ sqrt(area D0)+2sqrt(area D1) ≥ sqrt(A(2(n−p)))+2sqrt(A(2p)).
Rogers–Shephard gives area D≤6 area P. Consequently for all n,p,
area P≥ [sqrt A(2(n−p))+2sqrt A(2p)]²/6.
Along any sequence n→∞ choose subsequence t=p/n converging in [0,1/2]. By A(z)/z³→c, both terms have limiting n^{-3/2} constants, including t=0 since A(z)=O(z³) uniformly. Hence liminf B(n)/n³ ≥ (8c/6) min_t [(1−t)^{3/2}+2 t^{3/2}]². The minimum occurs t=1/5 (derivative proportional to −sqrt(1−t)+2sqrt t; signs change), bracket²=4/5, giving16c/15.

## Part B. Construct upper bound B(n)≤(4/135+o(1))n³ for all n
Use order3 integer matrix R(x,y)=(-y,x−y), R³=I and I+R+R²=0. It preserves Q(x,y)=x²−xy+y². The Euclidean norm |v|' from a determinant1 real linear map L is sqrt(2 Q(v)/sqrt3), since Gram form (2/sqrt3)*[[1,-1/2],[-1/2,1]] has determinant1. This is an area-preserving change of norm, not a lattice map used to change vertices.
Nonzero primitive vectors break into disjoint six-sets O∪(−O), O={v,Rv,R²v}; all six are distinct because R has order3 without real eigenvalue±1 and each O sums to0. In each six-set with norm≤r select the lexicographically first vector and its R-orbit (three primitive vectors); if norm≤r/2 also use its negative doubled orbit (three vectors of twice norm). Every selected orbit sums zero. Each ray appears at most once; opposite rays may appear at unequal multiples1 and2, never equal antipodes. Reserve finitely many entire six-sets as below.
Standard primitive lattice count in any fixed determinant1 lattice norm disk: C(r)=(6/π)r²+O(r log r) (Möbius inversion of lattice points in disk, count πr²+O(r+1), sum μ(d)/d²=6/π²). Primitive sum of norms L(r)=rC(r)−∫_0^r C(t)dt=(4/π)r³+O(r² log r). Reserve finite six-sets changes counts and lengths by O(1). Our count
n_r= (C(r)+C(r/2))/2+O(1)=(15/(4π))r²+O(r log r).
Perimeter in transformed Euclidean norm:
P_r=L(r)/2+L(r/2)+O(1)=(5/(2π))r³+O(r² log r).
Sort nonzero edge vectors counterclockwise and take successive cumulative sums. A set of distinct oriented rays summing to zero and spanning plane gives a convex closed polygon with exactly one vertex per edge; angular gaps <π since all vectors cannot lie in a closed half-plane through origin except if collinear, and the sorted edge list gives supporting lines. More explicitly, for each oriented edge e, cross products det(e,next vectors) are positive for the next vectors through <π, then nonpositive; partial sums of these cross products stay nonnegative until total0, so all other vertices lie on the left side. Strict turns and spanning yield strict convexity and all vertices distinct. Lattice coordinates by integer cumulative sums. Apply area-preserving L and planar isoperimetric inequality area≤P_r²/(4π), giving area/n_r³≤4/135+o(1).

All exact n: Fix closed vector sets Q4={(2,0),(-1,1),(-1,-2),(0,1)}, Q5={(1,0),(1,1),(0,1),(-2,1),(0,-3)}; each sums0, has distinct rays and no equal opposite edge vectors. Reserve every primitive direction's six-set appearing among those fixed edges, so no overlap with main orbit vectors. For n≡0 mod3 use no fixed edges; n≡1 use Q4; n≡2 use Q5. Need n−q edges, q=0,4,5, thus multiple3; choose radius r on discretized Q≤K², K integer, smallest with enough main orbit edges. Since n_r grows quadratically with O(r log r) error, overshoot O(r log r)=o(r²) and r~sqrt(4πn/15). Remove arbitrary whole 3-orbits until number exactly n−q; these removals preserve closure and absence of equal antipodes, and can only decrease perimeter. Retain more than one main orbit for large n (all span). Add chosen fixed vectors, extra O(1) perimeter, sort. Therefore same bound for every sufficiently large n.
To turn absence of equal opposite vectors into actual distinct Euclidean side lengths: integer shear S_k(x,y)=(x+ky,y), det1. For two edges their squared-length difference is polynomial in k with integer coefficients, identically zero iff vectors equal or opposite (coefficients of k², k, constant imply), both excluded. A finite union of root sets is finite; choose integer k beyond them. If all original coords have |x|,|y|≤M, coefficient magnitude≤4M² and nonzero leading integer coeff≥1 in absolute value; Cauchy root bound ≤1+4M². Explicit k=4M²+2 suffices. Thus feasible actual side lengths without changing area.

## Part C. New classical lower constant c≥3/202: multi-prime determinant deficits
Use Simpson's characterization quoted in Wagner Lemma1 (also primary Simpson, Bull Aust Math Soc42,1990,353–367). A(2k) is minimum Σ_{i<j}|det(v_i,v_j)| over primitive distinct directions (x_i,y_i) ordered admissibly, with (0,1) and 0<x_i≤y_i for others. Choose max Y=y_j, X=x_j, gcd(X,Y)=1 (Y>1 for large k). Removing j leaves admissible sequence, so
A(2k)≥A(2k−2)+Σ_{i≠j}|y_i X−x_i Y|.
Since at most Σ_{y≤Y}(y+1)=Y(Y+3)/2 different vectors, Y≥sqrt(2k)−O(1). All signed determinants nonzero. For any c, unique candidate with 1≤y≤Y: y≡αc modY, α=X^{-1} modY, x=(yX−c)/Y. If c=pd (p prime), and 0<{αd/Y}<1/p, then the positive signed candidate is p times the candidate for d, so nonprimitive. Likewise if 1−1/p<{αd/Y}<1, negative candidate for −pd is p times one for −d. We work away from thresholds, discarding finite boundary residues below. This argument does not assume the candidate itself satisfies slope bounds; if it does not, it is absent anyway.

Baseline: each odd absolute b has capacity2 signs, every even b=2d has capacity≤1, except d multipleY (O(L/Y) exceptions among b≤L), because at least one residue for ±d lies in (0,Y/2], hence its doubled signed candidate is nonprimitive. This is Wagner's original parity method.

First additional deficit for each odd d≤L/6, let t={α d/Y}. If t lies in outer thirds (0,1/3) or (2/3,1), p3 eliminates ≥1 signed candidate for absolute b=3d (odd), beyond baseline. If t∈(1/3,2/3), consider b=6d. For t∈(1/3,1/2), {2t}∈(2/3,1) gives p3 negative exclusion, {3t}∈(0,1/2) gives p2 positive exclusion. For t∈(1/2,2/3), {2t}∈(0,1/3) gives p3 positive, {3t}∈(1/2,1) p2 negative. Both signs excluded instead of only one, an additional loss. The chosen b for distinct odd d are distinct (odd 3d or v2=1 at 6d). This supplies ≥L/12−O(L/Y+1) extra missing candidates.

Second additional deficit for each odd d≤L/24 with 3∤d, t as above. If t in outer fifths (0,1/5) or (4/5,1), p5 eliminates one candidate at b=5d (odd). If t in middle fifth (2/5,3/5), at b=10d p2 and p5 eliminate opposite signs: for t∈(2/5,1/2), {2t}∈(4/5,1) p5 negative and {5t}∈(0,1/2) p2 positive; for t∈(1/2,3/5) signs reversed. In the remaining t∈(1/5,2/5) or (3/5,4/5), either {2t} or {4t} lies in middle third: e.g. for t<1/3 in first interval, {2t} is in middle third, while for 1/3<t<2/5, {4t} lies in middle third; other interval by symmetry. Apply the first middle-third proof to d'=2d or4d, losing both signs of absolute b=12d or24d. Relative to baseline each case supplies≥1 further deficit. Distinct selected b across d: 5d odd and 10d v2=1 are not divisible3, while 12d v2=2 and 24d v2=3 are divisible3, all disjoint from previous first-loss b (divisible3, v2≤1). Within each category multiplier fixed. Thus no double counting. Supplies ≥L/72−O(L/Y+1) losses since odd nonmultiples3 have density1/3.

All thresholds can be discarded uniformly by rejecting t with 120t integer (120 divisible6,10,12,24 and all denominators introduced). Since α is coprime Y, this discards at most120(⌊D/Y⌋+1) d in any interval1≤d≤D; same bound uniformly for first and second deficits. No asymptotic equidistribution of inverse residues is needed. Thus the total possible distinct primitive signed determinant candidates with 0<|c|≤L is ≤(3/2−1/12−1/72)L+O(L/Y+1)=(101/72)L+O(L/Y+1), with absolute implicit constant.
If b_1≤...≤b_{k−1} are determinant absolute values of remaining admissible vectors, counted with signs, j≤C(b_j)≤(101/72+O(1/Y))b_j+O(1). Sum lower bounds b_j≥max(0,(j−C0)/(101/72+C1/Y)) for absolute constants. Gives Σ b_j≥ (36/101)k²−O(k²/Y+k)=(36/101)k²−O(k^{3/2}). Summing Simpson recurrence over k yields A(2k)≥(12/101)k³−O(k^{5/2}), namely A(n)≥(3/202)n³−O(n^{5/2}) for even n. Bárány–Tokushige monotonicity or Simpson odd bound extends to odd n. Thus c≥3/202. This is a small but rigorous improvement over Wagner 1/72, credited method and p>2 heuristic. It is sufficient for upper ratio (4/135)/(3/202)=808/405<2; not a proof of the approximate c.

## Exact controls
Hosted JavaScript below. For 45 exact n in 40..72 and large n100,101,102,500,501,502,1000,1001,1002,2000,2001,2002, generates actual polygons, checks closure, opposite exclusion, ray uniqueness, strict turns, actual integer shear lengths; independently reconstructs convex hull and area. Total actual vertices12660. Separately exhausts 6,857 (X,Y) coprime cases 2≤Y≤150 with odd d≤30, rejecting exact boundary residues as in proof; verifies nonprimitivity statements directly by computing actual candidates and gcd, 97,620 first-loss and 65,224 second-loss controls PASS. This checker tests local arithmetic and actual constructions, not a finite approximation to the asymptotic proof.
```js
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a}
function rot([x,y]){return [-y,x-y]}
function orb(v){return [v,rot(v),rot(rot(v))]}
function Q([x,y]){return x*x-x*y+y*y}
function neg([x,y]){return [-x,-y]}
function key(v){return v.join(',')}
function lex(a,b){return a[0]-b[0]||a[1]-b[1]}
function canon(v){return [...orb(v),...orb(neg(v))].sort(lex)[0]}
const fix4=[[2,0],[-1,1],[-1,-2],[0,1]],fix5=[[1,0],[1,1],[0,1],[-2,1],[0,-3]];
let reserve=new Set([...fix4,...fix5].map(v=>key(canon(v.map(x=>x/gcd(...v))))));
function groups(K){
 let res=[],limit=2*K+2,seen=new Set();
 for(let x=-limit;x<=limit;x++)for(let y=-limit;y<=limit;y++){
  let v=[x,y];if(gcd(x,y)!==1||Q(v)>K*K)continue;
  let c=canon(v),k=key(c);if(seen.has(k)||reserve.has(k))continue;seen.add(k);
  res.push({q:Q(c),v:orb(c)});
  if(4*Q(c)<=K*K)res.push({q:4*Q(c),v:orb(c).map(w=>w.map(t=>-2*t))});
 }
 return res.sort((a,b)=>a.q-b.q||lex(a.v[0],b.v[0]));
}
function det(a,b){return a[0]*b[1]-a[1]*b[0]}
function half(v){return v[1]>0||(v[1]===0&&v[0]>=0)?0:1}
function angle(a,b){return half(a)-half(b)||-Math.sign(det(a,b))}
function verifyPoly(E){
 if(E.reduce((s,v)=>s+v[0],0)!==0||E.reduce((s,v)=>s+v[1],0)!==0)throw Error('closure');
 let set=new Set(E.map(key)),dirs=new Set(E.map(v=>key(v.map(x=>x/gcd(...v))))),M=Math.max(...E.flat().map(Math.abs));
 if(set.size!==E.length||dirs.size!==E.length||E.some(v=>set.has(key(neg(v)))))throw Error('directions');
 E=E.slice().sort(angle);let twice=0,p=[0,0],V=[p];
 for(let i=0;i<E.length;i++){let e=E[i];if(det(e,E[(i+1)%E.length])<=0)throw Error('turn');twice+=det(p,e);p=[p[0]+e[0],p[1]+e[1]];if(i+1<E.length)V.push(p)}
 let k=4*M*M+2,lengths=new Set(E.map(([x,y])=>(BigInt(x)+BigInt(k)*BigInt(y))**2n+BigInt(y)**2n));
 if(lengths.size!==E.length||twice<=0)throw Error('length');
 // independent direct convex hull of actual vertices
 let P=V.slice().sort(lex),lo=[],up=[];
 function push(L,p){while(L.length>=2&&det([L.at(-1)[0]-L.at(-2)[0],L.at(-1)[1]-L.at(-2)[1]],[p[0]-L.at(-1)[0],p[1]-L.at(-1)[1]])<=0)L.pop();L.push(p)}
 for(let v of P)push(lo,v);for(let v of P.slice().reverse())push(up,v);
 let hull=lo.slice(0,-1).concat(up.slice(0,-1));if(hull.length!==V.length)throw Error('hull');
 let hullA=hull.reduce((s,p,i)=>s+det(p,hull[(i+1)%hull.length]),0);if(hullA!==twice)throw Error('area');
 return {n:E.length,twice,ratio:twice/(2*E.length**3),shear:k,oppositeDirPairs:E.filter(v=>dirs.has(key(neg(v).map(x=>x/gcd(...v))))).length/2};
}
let polys=[],vertices=0;
for(let n of [...Array.from({length:33},(_,i)=>i+40),100,101,102,500,501,502,1000,1001,1002,2000,2001,2002]){
 let tail=n%3===1?fix4:n%3===2?fix5:[],need=(n-tail.length)/3,K=1,G;
 for(;K<100;K++){G=groups(K);if(G.length>=need)break}
 if(G.length<need)throw Error('radius');
 let p=verifyPoly(G.slice(0,need).flatMap(g=>g.v).concat(tail));p.K=K;polys.push(p);vertices+=n;
}
let modular=0,baselineLoss=0,extraLoss=0;
for(let Y=2;Y<=150;Y++)for(let X=1;X<Y;X++)if(gcd(X,Y)===1){
 let inv=1;while(X*inv%Y!==1)inv++;
 function frac(d){return ((inv*d%Y)+Y)%Y}
 function valid(c){let y=frac(c)||Y,x=(y*X-c)/Y;return gcd(x,y)===1}
 for(let d=1;d<=30;d+=2){
  let r=frac(d);if(120*r%Y===0)continue;
  let middle=3*r>Y&&3*r<2*Y;
  if(!middle){if(valid(3*d)&&valid(-3*d))throw Error('p3 outer')}
  else {if(valid(6*d)||valid(-6*d))throw Error('p2p3')}
  baselineLoss++;
  if(d%3===0)continue;
  if(5*r<Y||5*r>4*Y){if(valid(5*d)&&valid(-5*d))throw Error('p5 outer')}
  else if(5*r>2*Y&&5*r<3*Y){if(valid(10*d)||valid(-10*d))throw Error('p2p5')}
  else {let a=frac(2*d),b=frac(4*d),mult=(3*a>Y&&3*a<2*Y)?12:(3*b>Y&&3*b<2*Y)?24:0;if(!mult||valid(mult*d)||valid(-mult*d))throw Error('additional p3')}
  extraLoss++;
 }
 modular++;
}
text({polygons:polys.length,vertices,tail:polys.slice(-12),modular,baselineLoss,extraLoss});

```

Output summary: polygons45,vertices12660,modular6857,baselineLoss97620,extraLoss65224. Last three polygons n2000,2001,2002: twice areas 462395537,466178278,464346602, area/n³ 0.0288997210625,0.02909248182925818,0.02893477147731884; integer shear k7746 in all; radius norm parameter K39. These are upper witnesses, no finite optimality. 


## Scope and independent review (2026-12-27)
The original exact checker was rerun: 45 polygons, 12,660 actual vertices, 6,857 modular cases, 97,620 first-loss and 65,224 second-loss controls all passed. Analytic proof is separate from finite controls. The ratio limit itself and exact constant are not established. The prior discussion is credited above; this is an original scoped result, not a historical priority claim.
