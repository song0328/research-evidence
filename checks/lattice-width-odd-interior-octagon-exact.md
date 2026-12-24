# Sharp lattice-width bounds for centrally symmetric lattice polygons
Dated 2026-12-24. The root audited the author case split across gcd regimes, exact parity and successful-merge reductions, determinant/harmonic bounds, and symmetric quantitative Helly argument. Independent fresh Python controls use iterative Minkowski hull, vertex-pair support and direct integer point membership (not Pick): 168 random centrally symmetric lattice polygons (80 odd), 120 pair deletion witnesses, 32 sharp octagons w=3..34, all assertions passed. This establishes odd-width interior minimum (w²−1)/2 for every full-dimensional centrally symmetric lattice polygon, and exact octagon total ceil(w²/2)+7 for w≥3. General vertex-number bound only, no sharp claim k≥5. Literature: Aliev–Bassett–De Loera–Louveaux https://arxiv.org/pdf/1405.2480 Theorems 1–2 quantitative DBS; Cools–Lemmens https://arxiv.org/pdf/1702.01131 Thm2.4 minimal fixed-width polygons, distinct symmetry/vertex constraint; classical Mahler and Pick credited. Historical priority remains unconfirmed. Root rating 4.9 scoped exact theorem, not computational extrapolation.

Independent root control output: {'random': 168, 'odd': 80, 'sharp': 32, 'deletions': 120}
```python
import itertools,random,math
R=random.Random(242223)
def det(a,b):return a[0]*b[1]-a[1]*b[0]
def cross(a,b,c):return det((b[0]-a[0],b[1]-a[1]),(c[0]-a[0],c[1]-a[1]))
def hull(points):
 p=sorted(set(points)); f=[]
 for x in p:
  while len(f)>1 and cross(f[-2],f[-1],x)<=0:f.pop()
  f.append(x)
 g=[]
 for x in reversed(p):
  while len(g)>1 and cross(g[-2],g[-1],x)<=0:g.pop()
  g.append(x)
 return f[:-1]+g[:-1]
def zone(v):
 # independently accumulate Minkowski hull instead of subset mask
 p=[(0,0)]
 for a,b in v:p=hull(p+[(x+a,y+b) for x,y in p]) if len(p)>1 else [(0,0),(a,b)]
 return p
def width(P):
 dif=[(a[0]-b[0],a[1]-b[1]) for a,b in itertools.combinations(P,2)]
 x,y=max(abs(a) for a,b in dif),max(abs(b) for a,b in dif)
 W=min(x,y)
 # best bounding pair chosen by determinant; every projection bounded by W
 A,B=max(itertools.combinations(dif,2),key=lambda ab:abs(det(*ab)))
 den=abs(det(A,B));assert den
 X=W*(abs(A[1])+abs(B[1]))//den;Y=W*(abs(A[0])+abs(B[0]))//den
 for u,v in itertools.product(range(-X,X+1),range(-Y,Y+1)):
  if not (u or v):continue
  a=[u*x+v*y for x,y in P];W=min(W,max(a)-min(a))
 return W
def count(P):
 edges=list(zip(P,P[1:]+P[:1]))
 I=N=0
 # exact integer inequality, no Pick
 for x in range(min(x for x,y in P),max(x for x,y in P)+1):
  for y in range(min(y for x,y in P),max(y for x,y in P)+1):
   c=min(cross(a,b,(x,y)) for a,b in edges)
   N+=c>=0;I+=c>0
 return I,N
def random_v(k):
 v=[]
 while len(v)<k:
  a=(R.randint(-8,8),R.randint(-8,8))
  if a!=(0,0) and all(det(a,b) for b in v):v.append(a)
 return v
nc=odd=sharp=deletions=0
for k in range(2,9):
 for j in range(24):
  v=random_v(k);P=zone(v);assert len(P)==2*k,(v,P)
  w=width(P);I,N=count(P);nc+=1
  assert N>=(w*w+1)//2+2*k-1,(v,w,N)
  if w%2:odd+=1;assert I>=(w*w-1)//2,(v,w,I)
  if k>=4:
   z=next((P[:i]+P[i+1:i+k]+P[i+k+1:] for i in range(k) if width(P[:i]+P[i+1:i+k]+P[i+k+1:])==w),None)
   assert z is not None;deletions+=1
for w in range(3,35):
 m=w//2
 v=[(1,1),(m-1,m),(1,-1),(m,1-m)] if w%2 else [(1,-1),(m-1,2-m),(1,1),(m-1,m)]
 P=zone(v);assert len(P)==8;W=width(P);I,N=count(P);assert W==w and N==(w*w+1)//2+7,(w,W,N);sharp+=1
print(dict(random=nc,odd=odd,sharp=sharp,deletions=deletions))
```



## Frozen dependency 1
# Sharp odd-width interior count for integer parallelograms (Mathematical theorem)

Scope: integer parallelograms, not arbitrary centrally symmetric polygons. The latter remains open. This is a distinct planar lattice geometry task, following earlier proof component (lattice-width-central-polygons-sharp-point-counts-20261224.md).

Theorem. Every full-dimensional lattice parallelogram P of odd lattice width w=2m+1 has at least 2m(m+1)=(w²−1)/2 interior integer points. The bound is attained for every m≥0. It therefore also holds for any lattice polygon containing a lattice parallelogram of the same odd width. For a centrally symmetric lattice hexagon whose three edge generators are primitive, the same bound holds independently by the earlier area/parity theorem.

Proof. Translate P to Z(a,b)=[0,a]+[0,b], a,b independent integer vectors. Put g=gcd(a_1,a_2), h=gcd(b_1,b_2), reorder g≤h. The lattice L={(a·u,b·u):u∈Z²} is a full rank sublattice of G=gZ×hZ. Its index in Z² is A=|det(a,b)|=area(P), and d=[G:L]=A/(gh). By lattice-width definition, every nonzero L vector has ℓ_1 norm ≥2m+1. Thus the integer diamond B={|x|+|y|≤m} injects into Z²/L; any two of its points differ by ℓ_1 norm ≤2m. Write T=|B|=2m²+2m+1. Each coordinate residue class (x mod g,y mod h) lies in a single G-coset and hence has at most d points of B. Let c_{ij} be its population.

For any positive integer h, write m=ah+r, 0≤r<h. The central y residue population S0 is
S0=Σ_{k=−a}^a(2m−2h|k|+1)=(2a+1)(2m+1)−2ha(a+1).
Algebra gives hS0=T+h−1+2r(h−1−r). In particular hS0≥T+h−1. If r=0 or h−1, all other y residue populations are S0−1: for r=0 and s=1,…,h−1 the rows are y=s+kh for k=−a,…,a−1 (when a=0 no rows); their absolute values sum to h a², leaving S_s=2a(2m+1)−2ha²=S0−1. For r=h−1, the rows with y=s+kh have k=−a−1,…,a, and absolute sum h(a+1)², leaving S_s=(2a+2)(2m+1)−2h(a+1)²=S0−1. These formulas include h>m.

We claim A≥T+g+h−2. If g=1 this is immediate from hS0. Assume g≥2. If 1≤r≤h−2 then h≥3, and 2r(h−1−r)≥2(h−2)≥g−1 since g≤h; hence A=ghd≥hS0≥T+g+h−2. Otherwise r=0 or h−1. Since gd≥S0, if gd>S0 then A≥hS0+h≥T+g+h−2. Only equality gd=S0 remains. S0 is odd (odd number of odd row lengths), so g and d are odd. In central y residue all g entries c_{i0} must be d. In every nonzero y residue, sum S0−1=gd−1 and each entry ≤d implies exactly one entry equals d−1, the others d. Reflection (x,y)→(−x,y) gives c_{ij}=c_{−i,j}, so that unique exceptional x residue must equal its negative. Since g odd, it is x=0. Hence central x marginal equals hd−h+1, whereas all other x marginals equal hd. This makes central x marginal strictly below T/g because g>1,h>1, contradicting the same central-residue identity for modulus g, which gives gS0_x=T+g−1+2(m mod g)(g−1−m mod g)>T. Thus equality impossible and A≥T+g+h−2. Pick's theorem with B(P)=2(g+h) gives I=A−g−h+1≥T−1, as desired.

Sharpness: choose a=(m,m+1), b=(m+1,−m). Both primitive and det absolute T. The image lattice L has basis (m,m+1), (m+1,−m) (the matrix symmetric). Its shortest ℓ_1 length is 2m+1: for u=(p,q) with max(|p|,|q|)≥2, the squared Euclidean norm equals T(p²+q²)≥4T>(2m+1)²; remaining p,q∈{−1,0,1} nonzero have ℓ_1 lengths either 2m+1 or 2m+2 (for diagonal vectors, actually 2m+2). Thus width exactly 2m+1. Pick gives I=T−1. This also works m=0.

Independent controls:
- V8 actual integer parallelogram enumeration, half-box of generators x=0..7, y=−7..7, x>0 or y>0. Direct bounded direction width and actual strict point membership via determinant barycentric coordinates, not Pick. 3142 odd-width pairs, 226440 candidate integer point tests, no failures. Width/min I pairs: 1/0,3/4,5/12,7/24,9/40,11/60,13/84. The finite direction bound is exact: if support |a·u|+|b·u|≤w0=min(coordinate widths), inverse matrix gives |p|≤w0(|a_y|+|b_y|)/|det| and similarly |q|. Full verifier:
```js
let V=[];for(let x=0;x<=7;x++)for(let y=-7;y<=7;y++)if(x>0||y>0)V.push([x,y]);let D=(a,b)=>a[0]*b[1]-a[1]*b[0];let tested=0,pts=0,mins={},bad=[];for(let i=0;i<V.length;i++)for(let j=i+1;j<V.length;j++){let a=V[i],b=V[j],dd=D(a,b);if(!dd)continue;let det=Math.abs(dd),w=Math.min(Math.abs(a[0])+Math.abs(b[0]),Math.abs(a[1])+Math.abs(b[1]));let P=Math.floor(w*(Math.abs(a[1])+Math.abs(b[1]))/det),Q=Math.floor(w*(Math.abs(a[0])+Math.abs(b[0]))/det);for(let p=-P;p<=P;p++)for(let q=-Q;q<=Q;q++)if(p||q)w=Math.min(w,Math.abs(a[0]*p+a[1]*q)+Math.abs(b[0]*p+b[1]*q));if(w%2===0)continue;let loX=Math.min(0,a[0])+Math.min(0,b[0]),hiX=Math.max(0,a[0])+Math.max(0,b[0]),loY=Math.min(0,a[1])+Math.min(0,b[1]),hiY=Math.max(0,a[1])+Math.max(0,b[1]);let I=0;for(let x=loX;x<=hiX;x++)for(let y=loY;y<=hiY;y++){pts++;let s=D([x,y],b)*Math.sign(dd),t=D(a,[x,y])*Math.sign(dd);if(s>0&&s<det&&t>0&&t<det)I++}tested++;if(I<(w*w-1)/2)bad.push([a,b,w,I]);mins[w]=Math.min(mins[w]??Infinity,I)}text({tested,pts,mins,bad})
```
- Direct population finite control for all m=1..35 and 1≤g,h≤2m+2: construct actual coordinate residue populations of diamond, as below. No failure.
```js
let fails=[];for(let m=1;m<=35;m++)for(let g=1;g<=2*m+2;g++)for(let h=1;h<=2*m+2;h++){let C=new Int32Array(g*h);for(let x=-m;x<=m;x++)for(let y=-m+Math.abs(x);y<=m-Math.abs(x);y++)C[((x%g+g)%g)*h+(y%h+h)%h]++;let A=g*h*Math.max(...C);if(A-g-h+1<2*m*(m+1))fails.push([m,g,h,A])}text({num:fails.length,first:fails.slice(0,30)})
```
Output num=0.
- A weak attempt using only central y class max over x fails (104 cases in m=1..30, g,h≤2m+2 not necessarily ordered). Even with h≥g the pair (m,g,h)=(4,3,5) has central count exactly 3 each, whereas noncentral y=1 row includes residue x=0 count 4. The two-marginal/reflection argument is necessary in this proof.

Source comparison: Codenotti and Freyer, *Lattice reduced and complete convex bodies* (2024), DOI 10.1112/jlms.12982, https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/jlms.12982, Thm 1.4 bounds vertices of continuous lattice-reduced planar bodies by 6, but does not assert a lattice parallelogram of preserved width. Cools and Lemmens, *Minimal polygons with fixed lattice width*, https://arxiv.org/abs/1702.01131, studies inclusion-minimal general lattice polygons, not this interior minimum. Meyer–Reisner Mahler inequality provides area bound, previously credited. The elementary diamond injection is classical geometry of numbers; the new component here is the coordinate-gcd refinement of index by simultaneous residue margins and reflection. Targeted searches did not identify this exact interior formula; no priority claim.


## Frozen dependency 2
# Odd-width centrally symmetric lattice polygons: unimodular neighboring-ray reduction
Private exact theorem, 2026-12-24. Distinct extension of odd parallelogram result in earlier proof component (lattice-width-odd-parallelogram-interior-20261224.md). General centrally symmetric polygons remain unresolved.

Let P=Σ[0,v_i] full-dimensional integer planar zonotope, with nonparallel generator directions (each pair of opposite edges represented once). Write v_i=l_i e_i, primitive e_i, positive integer l_i. Width is min of Σ|u·v_i| for nonzero integer u; area is Σ_{i<j}|det(v_i,v_j)|; half-boundary length is Σl_i. Pick gives I=area−Σl_i+1.

Theorem (width-preserving merge). Suppose at least three generator rays exist and two cyclically consecutive primitive directions e,f in the projective angular order have |det(e,f)|=1. Choose their signs so the open positive cone between them has no other generator ray (including the final/first adjacency, by changing one sign). Changing generator signs translates the zonotope by a lattice vector, so does not affect any invariant. Use basis e,f to put the two weighted generators at (g,0),(0,h), g,h≥1. Every remaining generator has coordinates (p_i,q_i) with p_i q_i<0: neither axis nor the open cone, even after sign changes. Define A=Σ|p_i|, B=Σ|q_i|, K=Σ gcd(|p_i|,|q_i|). Then A,B≥1 and K≤min(A,B). Replace these two generators by (g,h), obtaining P'. For each functional (s,t) with st≥0, width contribution unchanged by triangle equality. For st<0, both integer magnitudes |s|,|t|≥1 and each remaining generator satisfies |sp_i+tq_i|=|s||p_i|+|t||q_i|, so total P' support width≥A+B. The original width w≤min(g+A,h+B) by coordinate directions. Therefore if g≤B or h≤A, A+B≥w and all new direction widths are ≥w. Since width never increases under merge, w(P')=w(P).
All other rays are outside the merged cone, so determinant contributions with the two original generators have the same sign and add exactly under merge. Area drops gh; boundary half-count drops g+h−gcd(g,h). Interior count drops gh−g−h+gcd(g,h)=(g−1)(h−1)+gcd(g,h)−1≥0. In particular if either edge is primitive, g=1 or h=1, the width and interior count are both exactly preserved. The merged ray is in the open cone, distinct from all surviving rays; one fewer direction.

Complementary theorem. Under the same unimodular neighboring-ray hypothesis, if g>B and h>A, the odd target bound follows immediately without merging: put x=g+A,y=h+B,t=min(x,y). Then t≥A+B+1, and w≤t. Area≥gh+gB+hA=xy−AB (other determinant terms nonnegative). Also g+h+K=x+y−A−B+K. Thus
I≥xy−AB−x−y+A+B−K+1
≥t²−(t−1)²/4−2t+2
=(t²−1)/2+(t−3)²/4.
Indeed xy−x−y=(x−1)(y−1)−1 is nondecreasing in x,y≥1, AB≤(A+B)²/4≤(t−1)²/4, and A+B−K≥max(A,B)≥1. Hence I≥(w²−1)/2. No parity assumption needed in this branch.

Consequences. Every CS lattice hexagon with at least one neighboring pair of primitive directions of determinant one satisfies I≥(w²−1)/2 for odd w, including all weights g,h and nonprimitive third edge: either merge to a parallelogram (previous exact theorem) or use direct complementary bound. For arbitrary vertex count the same bound is proved whenever successive applications of merge reduce to a parallelogram or to the complementary nonmerge regime. This is an exact sufficient structural class, not a universal reduction. A remaining possible obstacle is an irreducible zonotope with every adjacent primitive determinant≥2. All-primitive CS hexagons are independently solved by Mahler/Pick/parity, as in the preceding note.

Exact obstruction to universal merge: P=Z((3,−2),(3,−1),(0,2)), vertices (0,0),(3,−2),(6,−3),(6,−1),(3,1),(0,2). All primitive neighboring determinants 3. Width 5, area 15, B=8, I=12 equals target. Opposite-vertex-pair removal by merging each adjacent pair gives generators ((6,−3),(0,2)), ((3,1),(3,−2)), ((−3,4),(3,−1)), widths 4,3,3 respectively. Exact interior points: (1,0),(1,1),(2,−1),(2,0),(2,1),(3,−1),(3,0),(4,−2),(4,−1),(4,0),(5,−2),(5,−1). Direction width of original can be checked over |p|≤5,|q|≤10 via inverse of the first two generator rows at upper bound 5. Thus an equality hexagon need not contain an opposite-vertex-pair parallelogram of preserved width.

Independent finite control: enumerate actual hexagons with all generator vectors in half-box x=0..3, y=−3..3, x>0 or y>0; distinct nonparallel vectors. Directions are bounded by inverse of independent first two rows at coordinate upper bound w0. Classify every adjacent primitive determinant-one pair using exact integer signs. 1946 applicable pair instances (not distinct polygons), of which 1860 in merge regime, 86 in direct regime; no failures. 834 odd-width actual hexagons overall; 12 nonprimitive odd width hexagons with all adjacent determinant≥2 and with no width-preserving opposite vertex merge, the equality example above one. Code:
```js
let V=[];for(let x=0;x<=3;x++)for(let y=-3;y<=3;y++)if(x>0||y>0)V.push([x,y]);let D=(a,b)=>a[0]*b[1]-a[1]*b[0],G=(a,b)=>b?G(b,a%b):Math.abs(a);function width(v){let w=Math.min(v.reduce((s,a)=>s+Math.abs(a[0]),0),v.reduce((s,a)=>s+Math.abs(a[1]),0)),b=v[0],c=v[1],d=Math.abs(D(b,c));let P=Math.floor(w*(Math.abs(b[1])+Math.abs(c[1]))/d),Q=Math.floor(w*(Math.abs(b[0])+Math.abs(c[0]))/d);for(let p=-P;p<=P;p++)for(let q=-Q;q<=Q;q++)if(p||q)w=Math.min(w,v.reduce((s,a)=>s+Math.abs(p*a[0]+q*a[1]),0));return w};let cases=0,merged=0,direct=0,odd=0,nonmerge=0,bad=[],negative=null;for(let i=0;i<V.length;i++)for(let j=i+1;j<V.length;j++)for(let k=j+1;k<V.length;k++){let v=[V[i],V[j],V[k]],ds=[Math.abs(D(v[0],v[1])),Math.abs(D(v[0],v[2])),Math.abs(D(v[1],v[2]))];if(ds.includes(0))continue;let W=width(v),U=v.slice().sort((a,b)=>D(a,b)>0?-1:1),l=U.map(a=>G(a[0],a[1]));let I=ds.reduce((s,x)=>s+x,0)-l.reduce((s,x)=>s+x,0)+1;if(W%2)odd++;let has=false,act=false;for(let j=0;j<3;j++){let a=U[j],b=U[(j+1)%3],c=U[(j+2)%3];if(j===2)b=b.map(x=>-x);let g=l[j],h=l[(j+1)%3],delta=Math.abs(D(a,b))/(g*h);let s=[a[0]+b[0],a[1]+b[1]],wnew=width([s,c]);if(wnew===W)act=true;if(delta!==1)continue;has=true;cases++;let A=Math.abs(D(c,b))/h,B=Math.abs(D(a,c))/g;if(g<=B||h<=A){merged++;if(wnew!==W)bad.push({v,W,wnew,g,h,A,B});}else{direct++;if(I<(Math.min(g+A,h+B)**2-1)/2)bad.push({v,W,I})}}if(!has&&W%2&&l.some(x=>x>1)&&!act){nonmerge++;if(!negative)negative={v,W,I,ds,l}}}
text({cases,merged,direct,odd,nonmerge,bad,negative})
```
Output cases1946 merged1860 direct86 odd834 nonmerge12 bad[]; negative v=[[0,2],[3,-2],[3,-1]], W5 I12, ds=[6,6,3], l=[1,1,2] in sorted order.
A larger exploratory enumeration was terminated without result; not evidence.

Prior: Codenotti–Freyer 2024, *Lattice reduced and complete convex bodies*, DOI 10.1112/jlms.12982, Theorem1.4 continuous reduced bodies ≤6 vertices, not discrete exact merge. Cools–Lemmens arXiv:1702.01131 (*Minimal polygons with fixed lattice width*) classifies inclusion-minimal polygons generally, distinct from exact width/interior-preserving CS unimodular merge. Henk–Henze–Wills *Blichfeldt-type inequalities and central symmetry*, https://page.math.tu-berlin.de/~henk/preprints/henk%20henze%20wills%26blichfeldt-type%20inequalities%20and%20central%20symmetry.pdf, bounds interior/total via vertex count, not this width parity. General area Mahler–Reisner prior credited in preceding note. No firstness claim.

Further valid hexagon refinement (no new exhaustive check): for determinants X=|det(v1,v2)|,Y=|det(v1,v3)|,Z=|det(v2,v3)|, polar area is 8(XY+XZ+YZ)/[(X+Y)(X+Z)(Y+Z)], so Minkowski gives area−w²/2 ≥ XYZ/(XY+XZ+YZ). This is an explicit sufficient bound when harmonic determinant sum≥sum lengths−3/2. It does not automatically resolve cases with a very long edge and two short others. Not used for theorem.


## Frozen dependency 3
# Odd-width hexagons: polar-deficit bound closes all three edge lattice lengths ≥3
Private exact theorem. Extends earlier proof component (lattice-width-unimodular-edge-merge-20261224.md) and earlier proof component (lattice-width-odd-parallelogram-interior-20261224.md). Does not close minimum edge lattice length 1 or 2 in general.

Theorem. Every centrally symmetric integer hexagon of odd lattice width w whose three generator lattice lengths are each ≥3 has I≥(w²−1)/2. No assumption on primitive ray determinants. Moreover, an explicit harmonic bound below applies to every CS lattice hexagon, regardless of its edge multiplicities.

Notation. P=Z(v1,v2,v3), v1=g e1,v2=h e2,v3=k e3, primitive e_i, reorder g≥h≥k. Define X=|det(v1,v2)|,Y=|det(v1,v3)|,Z=|det(v2,v3)|, area A=X+Y+Z, S=g+h+k. Pick I=A−S+1. For odd width center is not integral (integral center implies all integer widths even), so I is even by reflection. Thus if I<(w²−1)/2, it is ≤(w²−1)/2−2, since the latter target is even. Equivalently a violation requires A−w²/2≤S−7/2.

Exact polar lemma. Translate P to center 0 and rotate each weighted generator by 90 degrees to n_i. The polar vertices are ±2 n_1/(X+Y), ±2 n_2/(X+Z), ±2 n_3/(Y+Z), since the supporting width in n_i direction is the sum of absolute determinants involving that edge. Order cyclically by signs; the area from successive determinant triangles is
area(P*)=4[X/((X+Y)(X+Z))+Y/((X+Y)(Y+Z))+Z/((X+Z)(Y+Z))]
=8(XY+XZ+YZ)/[(X+Y)(X+Z)(Y+Z)].
The scaled polar (w/2)P* has no nonzero lattice point in its interior, so Minkowski's theorem gives area(P*)≤16/w². As (X+Y)(X+Z)(Y+Z)=(X+Y+Z)(XY+XZ+YZ)−XYZ, rearrange:
A−w²/2≥H := XYZ/(XY+XZ+YZ)=1/(1/X+1/Y+1/Z).
Thus H>S−7/2 is sufficient for the odd-width interior bound (strict due parity).

Reduction: if any adjacent primitive determinant is 1, previous unimodular merge theorem settles the hexagon. Else all three primitive determinants d12,d13,d23≥2; in projective dimension 2 any pair of three directions can be made neighboring by choosing signs with the third outside the open cone. Merge weighted vectors v2,v3 into v2+v3 with such signs, leaving v1. This gives a parallelogram, and area decreases Z while boundary half-count decreases h+k−gcd(v2+v3). Therefore I(P)−I(P')=Z−h−k+gcd(v2+v3)≥hk−h−k+1≥0. If width preserved, prior odd parallelogram result immediately proves desired.

Otherwise some integer functional u gives P' width less than w, necessarily with e2·u and e3·u opposite strictly nonzero signs because all other functionals preserve the triangle-equality contribution. In the real basis e2,e3, e1 has coordinates of opposite signs with magnitudes d13/d23,d12/d23 (choice of signs as above), so |v1·u|≥g(d12+d13)/d23. Meanwhile original width w≤h d12+k d13 from the primitive lattice normal to e1. Hence failed merge implies
g(d12+d13)/d23 < w ≤ h d12+k d13 ≤ h(d12+d13),
and consequently d23>g/h and Z=hk d23>gk.
Combine X≥2gh,Y≥2gk,Z≥2hk and Z>gk. If g≤2h, H≥2ghk/S. If g≥2h, H>2ghk/(k+3h).

Analytical close for k≥3. In the first regime h≤g≤2h, F=2ghk−S²+(7/2)S is concave as a function of g, so its minimum occurs at an endpoint. At g=h, F=(2k−4)h²+(7−4k)h−k²+(7/2)k. Its derivative in h for h≥k≥3 is ≥4k²−12k+7>0, so min equals k(2k²−9k+21/2)>0. At g=2h, F=(4k−9)h²+(21/2−6k)h−k²+(7/2)k, derivative ≥8k²−24k+21/2>0, min k(4k²−16k+14)>0. Both final expressions positive at k=3 and increasing in bracket for k≥3. Thus H>S−7/2. In the second regime g≥2h,
2ghk/(k+3h)−S+7/2
is increasing in g since slope (2hk−k−3h)/(k+3h)>0 for h≥k≥3. Its value at g=2h is positive by the first regime endpoint. This proves theorem.

Sharp obstruction control from preceding note: Z((3,−2),(3,−1),(0,2)), g,h,k=2,1,1, pair determinants 3,6,6; H=108/72=3/2, S−7/2=1/2. Therefore the new direct parity threshold certifies its actual equality I=12, w5 despite every vertex-pair merge failing.

Independent actual controls (not proof by enumeration). Seven primitive triplets and eight length triplets, actual hull by subset sums/monotone chain, width from exact dual inverse bound, all strict lattice interior points counted independently of Pick. 56 actual hexagons, 56 exact rational direct polar shoelace checks, 26 odd-width cases, 70,738 candidate integer points, min odd slack I−(w²−1)/2=6, no failures. Code:
```js
let D=(a,b)=>a[0]*b[1]-a[1]*b[0];let T=[[[1,0],[1,2],[1,-2]],[[1,0],[1,3],[2,3]],[[1,1],[1,-1],[3,1]],[[0,1],[3,1],[3,2]],[[1,0],[2,3],[3,5]],[[1,0],[2,5],[1,-3]],[[1,0],[1,2],[8,3]]],L=[[3,3,3],[3,3,4],[3,4,5],[4,5,7],[3,7,11],[5,7,9],[5,12,17],[7,8,20]];function hull(P){P.sort((a,b)=>a[0]-b[0]||a[1]-b[1]);let cross=(a,b,c)=>D([b[0]-a[0],b[1]-a[1]],[c[0]-a[0],c[1]-a[1]]),lo=[],hi=[];for(let p of P){while(lo.length>=2&&cross(lo.at(-2),lo.at(-1),p)<=0)lo.pop();lo.push(p)}for(let p of P.slice().reverse()){while(hi.length>=2&&cross(hi.at(-2),hi.at(-1),p)<=0)hi.pop();hi.push(p)}return lo.slice(0,-1).concat(hi.slice(0,-1))}function wd(v){let w0=Math.min(v.reduce((s,a)=>s+Math.abs(a[0]),0),v.reduce((s,a)=>s+Math.abs(a[1]),0)),w=w0;let d=Math.abs(D(v[0],v[1])),p0=Math.floor(w0*(Math.abs(v[0][1])+Math.abs(v[1][1]))/d),q0=Math.floor(w0*(Math.abs(v[0][0])+Math.abs(v[1][0]))/d);for(let p=-p0;p<=p0;p++)for(let q=-q0;q<=q0;q++)if(p||q)w=Math.min(w,v.reduce((s,a)=>s+Math.abs(p*a[0]+q*a[1]),0));return w}let cases=0,odd=0,points=0,wrong=[],min=Infinity,polar=0;for(let t of T)for(let l of L){let v=t.map((a,i)=>a.map(x=>x*l[i])),p=hull(Array.from({length:8},(_,mask)=>v.reduce((s,a,i)=>mask>>i&1?[s[0]+a[0],s[1]+a[1]]:s,[0,0])));let w=wd(v),I=0,cen=v.reduce((s,a)=>[s[0]+a[0],s[1]+a[1]],[0,0]);let n=p.map((a,i)=>{let b=p[(i+1)%p.length],x=b[1]-a[1],y=a[0]-b[0],d=x*(2*a[0]-cen[0])+y*(2*a[1]-cen[1]);return [2*x,2*y,d]});let num=0n,den=1n;for(let i=0;i<n.length;i++){let a=n[i],b=n[(i+1)%n.length],z=BigInt(D(a,b)),q=BigInt(a[2]*b[2]);num=num*q+z*den;den*=q}let X=BigInt(Math.abs(D(v[0],v[1]))),Y=BigInt(Math.abs(D(v[0],v[2]))),Z=BigInt(Math.abs(D(v[1],v[2])));if(num*(X+Y)*(X+Z)*(Y+Z)!==16n*den*(X*Y+X*Z+Y*Z))wrong.push(["polar",t,l]);polar++;cases++;if(w%2===0)continue;odd++;for(let x=Math.min(...p.map(a=>a[0]));x<=Math.max(...p.map(a=>a[0]));x++)for(let y=Math.min(...p.map(a=>a[1]));y<=Math.max(...p.map(a=>a[1]));y++){points++;if(p.every((a,i)=>{let b=p[(i+1)%p.length];return D([b[0]-a[0],b[1]-a[1]],[x-a[0],y-a[1]])>0}))I++}let delta=I-(w*w-1)/2;min=Math.min(delta,min);if(delta<0)wrong.push(["I",t,l,w,I])}text({cases,polar,odd,points,min,wrong})
```
Output {"cases":56,"polar":56,"odd":26,"points":70738,"min":6,"wrong":[]}. Numeric operations integer exact in tested range, polar rational comparison BigInt.

Boundary: min edge length 1 or 2 with all primitive determinants≥2 and failed merge is still open. For example purely numerical lower H bound based only on X≥2gh,Y≥2gk,Z≥max(2hk,gk+1) fails the threshold for g=3,h=k=2 (H_lower=24/7<3.5); this does not show any polygon counterexample or even realizability of determinant minima. Do not confuse insufficient estimate with actual failure.

Prior: Minkowski convex body theorem and planar Mahler–Reisner product lower 8 classical; see Meyer–Reisner 2011 DOI 10.1007/s12188-011-0054-3 (prior note). Mahler's original *On the minimum determinant and the circumscribed hexagons*, https://carmamaths.org/resources/mahler/docs/098.pdf, concerns continuous symmetric convex domains/critical determinant, not these odd-width integer interior bounds. Codenotti–Freyer 2024 continuous lattice-reduced classification and Cools–Lemmens 2017 fixed lattice width minimal polygons credited earlier. Targeted search for hexagon polar determinant formula/width exact refinement did not identify this precise integer-parity statement; no firstness claim. 


## Frozen dependency 4
# Odd-width hexagons with shortest generator length 2: exact new bands
Proof 2026-12-24. Continue frozen earlier proof component (lattice-width-hexagon-polar-deficit-20261224.md). Not full shortest-length 2 theorem. The preceding polar proof establishes: for g≥h≥k, primitive determinant triple a=d12,b=d13,c=d23, weighted X=gh a,Y=gk b,Z=hk c, S=g+h+k, odd-width target I≥(w²−1)/2 follows from H=XYZ/(XY+XZ+YZ)>S−7/2. If an adjacent merge preserves width, I monotonicity and parallelogram theorem suffice. If merge of h,k fails, g(a+b)/c<w≤h a+k b, hence c>g/h and Z>gk. Any determinant-one pair already settled.

## New theorem 1: all odd-width hexagons with lengths (g,2,2)
Assume g≥2. Since odd width, g is odd (all lengths even implies every integer width even), hence g≥3. Assume all primitive determinant pairs ≥2 and merge of both length-2 edges fails, otherwise already resolved. Then c>g/2. We have X=2ga,Y=2gb,Z=4c>2g. Target H>g+1/2.
- a,b≥3: H>2g/(1+2/3)=6g/5>g+1/2 for g≥3.
- one a=2 and b≥3 (or swap): H>2g/(1+1/2+1/3)=12g/11>g+1/2 for g≥6. Remaining odd g=3,5: c≥2,3 respectively. For g3, X≥12,Y≥18,Z≥8 gives H≥72/19>7/2. For g5, X≥20,Y≥30,Z≥12 gives H≥6>11/2.
- a=b=2: w≤2(a+b)=8, from primitive normal to long edge. For g≥5, w odd implies w≤7≤2g−1. Area A=g*2(a+b)+4c≥gw+4c, so A−w²/2≥gw−w²/2+4c>w/2+2g>g+1/2. This directly implies target (indeed stronger than required threshold). If g3, put primitive e1=(1,0), orient e2,e3 with y=2; their x coordinates both odd, so c=2|x2−x3|≥4. Hence X=Y=12 and Z≥16, H≥48/11>7/2. All cases closed.

## New theorem 2: a growing near-balanced band for shortest length 2
Take g≥h≥2,k=2. Suppose all primitive determinants≥2. They cannot all be 2: normalize first primitive ray to (1,0), orient second and third to y=2, x coordinates odd, hence their determinant divisible by 4 and nonzero. Thus some determinant ≥3. At least one of X,Y,Z exceeds its baseline 2gh,4g,4h by factor ≥3/2. Since gh≥2g≥2h, the smallest possible decrease in reciprocal sum comes from increasing the largest baseline X; therefore
H≥1/[1/(3gh)+1/(4g)+1/(4h)]=12gh/[3(g+h)+4].
Write s=g+h. Multiply H>s−3/2 by denominator; using 12gh=3s²−3(g−h)², this is equivalent to 6(g−h)²<s+12. Hence all odd-width hexagons in that band satisfy target. In particular all g=h, all consecutive g=h+1, and a growing O(sqrt(g+h)) band suffice. Determinant-one cases covered by prior result.

## New theorem 3: unbalanced band
For h≥3,k=2, if g>(h−3/2)(3h+2)/(h−2), this implies g≥2h (check ratio minus 2h: numerator (h−3/2)(3h+2)−2h(h−2)=h²+(3/2)h−3>0 for h≥3). In failed merge regime preceding harmonic lower H>4gh/(3h+2) gives H>g+h−3/2 by precisely the stated inequality. Successful merge and determinant-one already resolved. Thus all such unbalanced lengths satisfy target. Together with theorem 1 and near-balanced band, leaves an intermediate region.

## Exact negative controls
1. Harmonic criterion alone does not cover all shortest-length 2. Take v=(6,0),(3,12),(2,4). Primitive determinant pair (a,b,c)=(4,2,2), weighted X72,Y24,Z12, gcds (6,3,2). w11, I=98, H=1/(1/72+1/24+1/12)=36/5=7.2 ≤ S−7/2=7.5. The short-pair merge preserves w11; all three cyclic merges give widths 11,11,5. Therefore no actual target failure. This is outside near-balanced and unbalanced bands and demonstrates why harmonic lower alone is not a universal certificate.
2. Even a failed short-pair merge does not force harmonic threshold in the shortest-length 1 case: v=(4,0),(1,2),(−1,3), lengths (4,1,1), primitive det (2,3,5), weighted X8,Y12,Z5. w5,I20, H=120/49≈2.449<S−7/2=2.5. Selected short-pair sum (0,5), remaining (4,0), gives width4; other merges preserve w5 (widths 5,4,5 cyclic). No counterexample to desired interior bound, only failure of this individual proof route.
3. Scoped finite search status explicitly not theorem: normalized e1=(1,0), e2=(p,a), e3=(q,b), 2≤a,b≤6, 1≤p<a, |q|≤9, primitive conditions, 2≤c≤12, gcd lengths shortest=2,h≥3,total S≤30. After H failure filter 1432 actual widths examined; first odd H-insufficient example is negative control1, no all-three-fail case observed. Separate wider bounded check S≤60,a,b≤15, |q|≤15, c≤40 and both H-insufficiency + necessary failed-short-pair condition left 366 actual widths; none odd with failed short-pair. Shortest=1 bounded check S≤30,a,b≤8,|q|≤8,c≤30 left 12438 widths after arithmetic filters; no all-three-fail odd H-insufficiency. These are limited normalized boxes, not classification or proof of all cases. No further large sweep.

## Fresh actual independent controls
Seven primitive triplets and nine gcd triples (theorem 1, near-balanced band, unbalanced band), integer hull constructed from subset sums and direct strict lattice point count. 63 actual hexagons, 28 odd width, 10,208 strict candidate checks, min slack2, 12/12/4 odd in the three theorem bands, zero failures.
```js
let D=(a,b)=>a[0]*b[1]-a[1]*b[0],T=[[[1,0],[1,2],[1,-2]],[[1,0],[1,3],[2,3]],[[1,1],[1,-1],[3,1]],[[0,1],[3,1],[3,2]],[[1,0],[2,3],[3,5]],[[1,0],[2,5],[1,-3]],[[1,0],[1,2],[8,3]]],L=[[3,2,2],[5,2,2],[9,2,2],[4,3,2],[5,5,2],[8,7,2],[11,9,2],[17,3,2],[20,4,2]];function hull(P){P.sort((a,b)=>a[0]-b[0]||a[1]-b[1]);let cross=(a,b,c)=>D([b[0]-a[0],b[1]-a[1]],[c[0]-a[0],c[1]-a[1]]),lo=[],hi=[];for(let p of P){while(lo.length>=2&&cross(lo.at(-2),lo.at(-1),p)<=0)lo.pop();lo.push(p)}for(let p of P.slice().reverse()){while(hi.length>=2&&cross(hi.at(-2),hi.at(-1),p)<=0)hi.pop();hi.push(p)}return lo.slice(0,-1).concat(hi.slice(0,-1))}function wd(v){let w0=Math.min(v.reduce((s,a)=>s+Math.abs(a[0]),0),v.reduce((s,a)=>s+Math.abs(a[1]),0)),w=w0;let d=Math.abs(D(v[0],v[1])),p0=Math.floor(w0*(Math.abs(v[0][1])+Math.abs(v[1][1]))/d),q0=Math.floor(w0*(Math.abs(v[0][0])+Math.abs(v[1][0]))/d);for(let p=-p0;p<=p0;p++)for(let q=-q0;q<=q0;q++)if(p||q)w=Math.min(w,v.reduce((s,a)=>s+Math.abs(p*a[0]+q*a[1]),0));return w}let cases=0,odd=0,points=0,wrong=[],min=Infinity,band=[0,0,0];for(let t of T)for(let l of L){let v=t.map((a,i)=>a.map(x=>x*l[i])),p=hull(Array.from({length:8},(_,mask)=>v.reduce((s,a,i)=>mask>>i&1?[s[0]+a[0],s[1]+a[1]]:s,[0,0])));let w=wd(v),I=0;cases++;if(w%2===0)continue;odd++;let [g,h]=l;if(h===2)band[0]++;else if(6*(g-h)**2<g+h+12)band[1]++;else if(2*(h-2)*g>(2*h-3)*(3*h+2))band[2]++;else wrong.push(["outofband",l]);for(let x=Math.min(...p.map(a=>a[0]));x<=Math.max(...p.map(a=>a[0]));x++)for(let y=Math.min(...p.map(a=>a[1]));y<=Math.max(...p.map(a=>a[1]));y++){points++;if(p.every((a,i)=>{let b=p[(i+1)%p.length];return D([b[0]-a[0],b[1]-a[1]],[x-a[0],y-a[1]])>0}))I++}let delta=I-(w*w-1)/2;min=Math.min(delta,min);if(delta<0)wrong.push(["I",t,l,w,I])}text({cases,odd,points,band,min,wrong})
```
Output cases63 odd28 points10208 band[12,12,4] min2 wrong[].

Sources and scope: inherits exact Mahler/Minkowski polar framework and source comparison in preceding note. New addition is determinant-2 parity obstruction and precise gcd ratio bands, not new general continuum area result. Primary Mahler *On the minimum determinant and the circumscribed hexagons* https://carmamaths.org/resources/mahler/docs/098.pdf ; Codenotti–Freyer 2024 DOI10.1112/jlms.12982, Cools–Lemmens arXiv:1702.01131. No firstness or global hexagon theorem claim.


## Frozen dependency 5
# All odd-width CS hexagons with at least two primitive edge generators
Mathematical theorem 2026-12-24. Continues frozen earlier proof component (lattice-width-hexagon-length-two-bands-20261224.md) and earlier proof component (lattice-width-hexagon-polar-deficit-20261224.md). This theorem does not cover gcd triples (g,h,1) with h≥2 or the remaining shortest-two intermediate band.

Theorem. Every centrally symmetric integer hexagon with generator gcd lengths (g,1,1) and odd width w satisfies I≥(w²−1)/2. Moreover infinitely many equality examples have all three opposite vertex-pair merges strictly decrease width.

Background. Previous exact polar bound for CS hexagon with weighted determinant triple X,Y,Z, area A=X+Y+Z and S=sum lengths gives H=XYZ/(XY+XZ+YZ)≤A−w²/2. For odd w, I even, so H>S−7/2 suffices for I≥(w²−1)/2. Here S=g+2, threshold H>g−3/2. Previous parallelogram and unimodular edge merge theorems settle a successful merge or any primitive determinant one. Any merge replaces two adjacent weighted rays by their sum; if width retained, I does not increase under merge since area drop≥product of lengths and half-boundary drop≤sum lengths−1. The current proof uses these established results.

Normalize via unimodular change: v1=(g,0), v2=(p,a),v3=(q,b), with a,b≥2, c=|pb−qa|≥2 (signs of shorts chosen above long ray, so adjacent). A=g(a+b)+c, I=A−g−1, H/g=1/(1/a+1/b+g/c). g=1 already covered all primitive hexagon by odd parity and strict area bound, so assume g≥2.

New necessary failed-merge bound valid generally: when merging directions j,k fails, there exists nonzero integer functional u whose dot products with the two primitive rays have nonzero opposite signs, and whose remaining primitive ray dot product is nonzero (because remaining ray is outside open cone, choose its sign). Write r=|u·e_i|, s=|u·e_j|, t0=|u·e_k|. Then
d_jk r = d_ik s + d_ij t0,
g_i r+|g_j s−g_k t0|≤w−1,
g_i r+g_j s+g_k t0≥w.
Thus r≥ceil((d_ij+d_ik)/d_jk), and g_i r≤w−1. In particular all-three-failure forces these inequalities simultaneously for all three choices of i. In current normalized g,1,1 case a failed short-pair merge implies r=|horizontal coefficient|≥1, gr≤w−1, and rc=b|u·e2|+a|u·e3|≥a+b=:A0. Hence c≥A0/r≥g A0/(w−1).

If w≤2g−1, w≤A0 by vertical functional. Then I≥g(w−1)+c−1≥(w²−1)/2+c−1≥target. Otherwise w=2g+t with positive odd t.

## Case I: a or b equals 2
Swap shorts to a=2. By shear normalize p=1 (primitive with a=2 forces p odd). Three exact functional bounds:
w≤b+2,
w≤g+1+|b−c|/2, using min of (1,0),(1,−1) and min(|q|,|q−b|)=|b−c|/2,
w≤2g+c using (2,−1).
Thus b≥2g+t−2,c≥t, |b−c|≥2g+2t−2.
If b≥c and t≤2g+1, A=g(b+2)+c≥2g²+2gt+(g+1)c. Since (g+1)t−t²/2−g−1/2=(t−1)(2g+1−t)/2≥0, A−w²/2≥g+1/2, direct target.
If b≥c and t>2g+1 then c≥t>2g, so H/g=1/(1/2+1/b+g/c)>1/(1+1/b)>1−3/(2g) (b≥2g+t−2 and g≥2). Thus H>g−3/2, parity target.
If c≥b, c≥4g+3t−4≥4g−1 and b≥2g−1. For g≥3, 1/2+1/b+g/c≤1/2+1/5+3/11<1, thus H>g. For g=2, H≥1/(1/4+1/4+1/2)=1>g−3/2. This closes case I.

## Case II: a,b≥3
If short pair merge succeeds, immediate previous result. Hence assume failure and use c≥A0/r above.
If slopes p/a,q/b do not belong to a common closed unit interval with integer endpoints, some integer n lies strictly between them. The functional (1,−n) gives w≤g+|p−an|+|q−bn|≤g+c/min(a,b) (since opposite signs, c=b|p−an|+a|q−bn|). Thus c≥3(w−g)=3(g+t) and H/g≥1/(2/3+g/c)>1. This closes.
Otherwise shear by the common lower integer endpoint to 0≤p≤a,0≤q≤b. Horizontal functional (1,0) and (1,−1) give w≤g+min(p+q,A0−p−q), so A0=2g+2t+L, L≥0. Put d=2p−a,e=2q−b. Then |d+e|≤L and |d|+|e|≥t from functional (2,−1). We have
A−w²/2 = g L−t²/2+c.
- t=1: gr≤w−1=2g ⇒ r≤2. Thus c≥A0/2≥g+1, direct gap≥g+1/2.
- 3≤t≤2g+1 and L<t: d,e have strictly opposite signs. Then 2c=|bd−ae|=b|d|+a|e|≥[A0 t−|a−b|L]/2, because |d|+|e|≥t and ||d|−|e||=|d+e|≤L. Since a,b≥3, |a−b|≤A0−6, so c≥[A0 t−(A0−6)L]/4. Substituting A0=2g+2t+L gives
A−w²/2≥gt/2+L(g/2−t/4−L/4+3/2).
The RHS is concave in L∈[0,t], endpoints gt/2 and gt−t²/2+3t/2. First ≥g+1/2 since t≥3. Second concave in t∈[3,2g+1], endpoints 3g and 2g+1, both ≥g+1/2. Direct target.
- 3≤t≤2g−1 and L≥t: A−w²/2≥gt−t²/2+c≥g−1/2+2 (minimum quadratic on [1,2g−1] occurs at endpoints). Direct target.
- t=2g+1 and L≥t: r≤(w−1)/g=4; A0≥2g+3t=8g+3, so c≥ceil(A0/4)≥2g+1. Gap≥gt−t²/2+c=−g−1/2+c≥g+1/2. Direct target.
- t>2g+1, any L≥0: c≥g(2g+2t)/(2g+t−1)>3g/2, and A0>6g. Since a,b≥3, 1/a+1/b≤1/3+1/(A0−3) (maximum on a∈[3,A0−3] attained at endpoints). Hence H/g>1/[1+1/(A0−3)]>1−3/(2g) for g≥2. Parity target.
All t cases exhausted, independent of merge of the other two adjacent pairs.

## Infinite sharp nonmerge family
For every m≥1 choose g=2m,
v1=(2m,0),v2=(m+1,2m+1),v3=(m,2m+1).
Both shorts primitive since gcd(m,2m+1)=gcd(m+1,2m+1)=1. All three primitive determinants equal 2m+1≥3. Width exactly 4m+1: u=(1,0) attains; r=0 (vertical nonzero) gives ≥4m+2; |r|≥3 gives long contribution≥6m≥4m+1; |r|=2 gives long4m and two short dot products differing by2 in absolute difference, hence their absolute sum≥2; |r|=1 gives min short sum 2m+1 because for integer s the two short projections are (up to sign) m+1+(2m+1)s and m+(2m+1)s, with minima at s=0,−1. Therefore w=4m+1. Area A=2m(4m+2)+(2m+1), S=2m+2, I=8m²+4m=(w²−1)/2. All three opposite-pair deletions strictly reduce width: merge shorts, functional (2,−1) gives width4m; merge long+first short, remaining second, functional (1,−1) gives 2m+1; merge second short−long, remaining first, functional (1,0) gives 2m+1. Thus not only an upper witness, but infinitely many exact minimizers even when every merge fails.

## Independent actual direct controls
86 actual hulls from eleven short primitive direction pairs × six g values plus sharp family m1..20. Exact width via inverse row bound, actual strict point-in-convex-polygon count (not Pick). 43 odd-width cases, 57,060 candidate integer points, 22 equality cases, two odd cases w>4g+1 and both failed short merge. Example v=(3,0),(3,17),(13,19), w19,w'10,I268. No failures.
```js
let D=(a,b)=>a[0]*b[1]-a[1]*b[0],T=[[[1,2],[1,-2]],[[1,3],[2,3]],[[1,3],[2,5]],[[1,5],[3,7]],[[3,17],[13,19]],[[5,23],[16,27]],[[2,5],[1,-3]],[[1,2],[8,3]],[[2,3],[1,3]],[[7,19],[11,23]],[[4,9],[-3,8]]],G=[2,3,4,5,7,11];function hull(P){P.sort((a,b)=>a[0]-b[0]||a[1]-b[1]);let cross=(a,b,c)=>D([b[0]-a[0],b[1]-a[1]],[c[0]-a[0],c[1]-a[1]]),lo=[],hi=[];for(let p of P){while(lo.length>=2&&cross(lo.at(-2),lo.at(-1),p)<=0)lo.pop();lo.push(p)}for(let p of P.slice().reverse()){while(hi.length>=2&&cross(hi.at(-2),hi.at(-1),p)<=0)hi.pop();hi.push(p)}return lo.slice(0,-1).concat(hi.slice(0,-1))}function wd(v){let w0=Math.min(v.reduce((s,a)=>s+Math.abs(a[0]),0),v.reduce((s,a)=>s+Math.abs(a[1]),0)),w=w0;let d=Math.abs(D(v[0],v[1])),p0=Math.floor(w0*(Math.abs(v[0][1])+Math.abs(v[1][1]))/d),q0=Math.floor(w0*(Math.abs(v[0][0])+Math.abs(v[1][0]))/d);for(let p=-p0;p<=p0;p++)for(let q=-q0;q<=q0;q++)if(p||q)w=Math.min(w,v.reduce((s,a)=>s+Math.abs(p*a[0]+q*a[1]),0));return w}let V=[];for(let t of T)for(let g of G)V.push([[g,0],...t]);for(let m=1;m<=20;m++)V.push([[2*m,0],[m+1,2*m+1],[m,2*m+1]]);let cases=0,odd=0,points=0,wrong=[],min=Infinity,sharp=0,large=0,largeFail=0,example=null;for(let v of V){let p=hull(Array.from({length:8},(_,mask)=>v.reduce((s,a,i)=>mask>>i&1?[s[0]+a[0],s[1]+a[1]]:s,[0,0]))),w=wd(v),I=0,g=v[0][0];cases++;if(w%2===0)continue;odd++;for(let x=Math.min(...p.map(a=>a[0]));x<=Math.max(...p.map(a=>a[0]));x++)for(let y=Math.min(...p.map(a=>a[1]));y<=Math.max(...p.map(a=>a[1]));y++){points++;if(p.every((a,i)=>{let b=p[(i+1)%p.length];return D([b[0]-a[0],b[1]-a[1]],[x-a[0],y-a[1]])>0}))I++}let delta=I-(w*w-1)/2;min=Math.min(delta,min);if(delta===0)sharp++;if(w>4*g+1){large++;let a=v[1],b=v[2];if(a[1]*b[1]<0)b=b.map(x=>-x);let wq=wd([v[0],[a[0]+b[0],a[1]+b[1]]]);if(wq<w){largeFail++;if(!example)example={v,w,wq,I}}}if(delta<0)wrong.push({v,w,I})}text({cases,odd,points,min,sharp,large,largeFail,example,wrong})
```
Output cases86 odd43 points57060 min0 sharp22 large2 largeFail2 example as above wrong[].
Prior comparison: inherits primary Minkowski/Mahler, Codenotti–Freyer, Cools–Lemmens citations in earlier frozen notes. New contribution is exact shear/short functional estimates with sharp failed-merge integer denominator condition, not a new continuum area inequality. No firstness or general CS claim.


## Frozen dependency 6
# Odd-width CS hexagons with one primitive generator: new exact scoped theorem
Proof 2026-12-24. Continues earlier proof component (lattice-width-hexagon-two-primitive-edges-20261224.md) (all (g,1,1)) and previous k2 bands. This theorem concerns (g,h,1), g≥h≥2, not all such hexagons.

Results:
A. All odd widths w≤2g+1 satisfy I≥(w²−1)/2, no slope condition. If w=2g+1, all primitive determinants≥2, and merge of shorter weighted rays fails, then I≥(w²−1)/2+2, strictly.
B. Normalize long primitive ray to horizontal and orient shorter rays with positive vertical component. If the shorter primitive slopes lie in a common closed unit interval with integer endpoints (allowing simultaneous integer shear), then all odd w≤4g+1 satisfy target.
C. Infinite actual sharp configurations (g,h,1) with determinant-one pair (previous theorem), and infinite strict configurations with all-three merges failing and all primitive determinants≥3, explicit below. No general hexagon theorem claim.

Notation: generators v1=(g,0),v2=(hp,ha),v3=(q,b), with primitive (p,a),(q,b) and a,b>0. For the all-determinant≥2 remainder assume a,b≥2 and c=|pb−qa|≥2. Define A0=ha+b,C=h c, area A=g A0+C, I=A−g−h. Odd width center nonintegral, so I even and target even. Desired area gap A−w²/2≥g+h−1/2. Determinant-one cases already have target by previous theorem, but strict assertion limited to all determinants≥2. If short merge preserves width, previous parallelogram and monotonic I theorem solve lower. Otherwise integer witness with r=|horizontal coefficient|≥1 obeys gr≤w−1 and C r=h[b|u·e2|+a|u·e3|]≥h(a+b)=A0+(h−1)b. This is weighted version of previous frozen failed-merge identity.

If w≤2g−1, then A0≥w and C≥2h; I≥g(w−1)+C−h≥(w²−1)/2. For rest write w=2g+t with positive odd t.

A, t=1, slopes not in common unit interval. There is an integer strictly between slopes: shear to make p,q opposite nonzero signs. Set P=|hp|≥h,Q=|q|≥1. Horizontal support gives P+Q≥g+1, and C=bP+haQ. If b≤ha, C≥b(g+1)+ha−b≥2g+2h; if b≥ha, C≥ha(g+1)≥2h(g+1)>2g+h. Thus in both cases C>2g+h. Since A0≥w, A−w²/2≥−g−1/2+C>g+h−1/2: strict by parity. This does not depend on short-merge failure.

B, common interval slopes. Shear to 0≤p≤a,0≤q≤b. Horizontal functionals (1,0),(1,−1) give w≤g+min(hp+q,A0−hp−q). Thus A0=2g+2t+L with integer L≥0, and d=h(2p−a),e=2q−b satisfy |d+e|≤L; |d|+|e|≥t by functional (2,−1). Moreover 2C=|b d−ha e|. The area gap is gL−t²/2+C. Assume selected short merge fails (otherwise result follows prior theorem).

- t=1: r≤2. Then C≥(A0+(h−1)b)/2≥g+1+(h−1)b/2. Gap≥g+h−1/2+gL+(h−1)(b−2)/2. Equality can occur only if L=0,b=2. But primitive q=1 then gives e=0, so |d+e|≤L=0 forces d=0; hence p=a/2 and primitive implies a=2,p=1, parallel shorter rays, impossible. Strict by parity. Together with A proves all slope case at t1.
- t=3,L<t: d,e nonzero opposite signs. Hence a,b≥3, since primitive slope with denominator 2 in [0,1] has numerator 1 and corresponding d/e zero. |d|≥h and |e|≥1. If L=0, |d|=|e|≥h and C≥h A0/2=h(g+3)≥g+h+4. Gap≥g+h−1/2. If L=1 or2, C=(b|d|+ha|e|)/2≥3h≥h+4. Since gL≥g, gap≥g+h−1/2.
- 5≤t≤2g+1 and L<t: d,e again opposite nonzero, so min(ha,b)≥3. By |d|+|e|≥t and ||d|−|e||≤L,
C≥[A0 t−|ha−b|L]/4≥[A0 t−(A0−6)L]/4.
Hence gap≥gt/2+L(g/2−t/4−L/4+3/2). Concave in L on [0,t], endpoint values gt/2 and gt−t²/2+3t/2. First ≥5g/2≥g+h−1/2. Second concave in t, on [3,2g+1] endpoints 3g and 2g+1, both ≥g+h−1/2. Target proved.
- L≥t and 3≤t≤2g−1: gap≥gt−t²/2+C≥g−1/2+2h≥g+h−1/2.
- L≥t,t=2g+1: r≤4. If b≥4, C≥(A0+(h−1)b)/4≥(8g+3+4(h−1))/4≥2g+h−1/4, so integer C≥2g+h. Gap≥−g−1/2+C gives target. If b=2 or3 and L≥t+1, gain g(L−t)≥g≥h. For b2, e=0 forces C=|d|≥t; for b3 failed merge gives C≥ceil((8g+3+3(h−1))/4)≥2g+1=t. Thus gap≥−g−1/2+g+C≥2g+1/2≥g+h−1/2.
Only L=t, b=2 or3 remains. Then A0=8g+3.
   b2: e=0, so C=|d|=t (upper from |d+e|≤t, lower from |d|+|e|≥t). Hence h divides t=2g+1; also ha=8g+1, so h divides 8g+1−4(2g+1)=−3. Thus h=3, a=(8g+1)/3, p=g or (5g+1)/3. In first case (3,−1), in second (3,−2), gives width 3g+(g−1)+1=4g<w, contradiction. These hypothetical boundary rows are impossible for stated width.
   b3: primitive q=1 or2 so e=±1; ha=8g. Then |d|≥2g. If d,e same sign, |d+e|≤2g+1 forces |d|=2g, whence C=|3d−8g e|/2=g, contradicting C≥(8g+3+3(h−1))/4≥2g+1. If opposite signs, C≥(3*2g+8g)/2=7g≥2g+h. Direct target.
All required t odd up to 2g+1 covered. Slopes straddling an integer at larger t, or t>2g+1 (w>4g+1), not addressed except if independent prior harmonic criterion or merge succeeds.

## Explicit families
Sharp family (already within prior adjacent unimodular theorem, not claim novelty): for m≥2, v=((m+1,−m−1),(m,m),(1,0)), gcds=(m+1,m,1). Width w=2m+1: for any nonzero u=(p,q), if both p−q,p+q nonzero then weighted sum≥(m+1)+m=2m+1; if p=q nonzero then second weight2m|p| plus |p|≥2m+1; if p=−q nonzero then first2(m+1)|p|≥2m+2. Functional (1,1) attains2m+1. Area=2m(m+1)+2m+1; S=2m+2; I=2m²+2m target. There is a primitive determinant-one pair.

New strict all-three-merge-fail family for h≥2: generators v1=(2h,0),v2=(h,3h),v3=(h+1,h+2), gcds (2h,h,1), primitive determinants 3,h+2,2h+1≥3. Width4h+1: r0 gives vertical≥4h+2, |r|≥3 long contribution≥6h≥4h+1; |r|=2, short contributions ≥2h (at s=−1 each abs h; otherwise at least first≥2h, after sign assume r=2); |r|=1, short contributions min2h+1 at s=0,−1. Thus horizontal attains. Area=2h(4h+2)+h(2h+1), I=10h²+2h, slack2h(h−1)>0. Short sum (2h+1,4h+2) gives u=(2,−1) width4h<w. Long+v3 merge, remaining v2, u=(1,−1) gives (2h−1)+2h=4h−1<w. Wrap merge v2−v1, remaining v3, u=(1,0) gives h+(h+1)=2h+1<w. This proves strict boundary theorem nonvacuous even if all merges fail.

## Actual controls
Independent direct hull and interior checks using subset sums, monotone chain and strict cross-product point membership, width finite dual inverse bound. Actual 30 hexagons and 45,272 candidate integer points, no odd violations. Four common-interval failed-short-merge examples with different branches:
v=(2,0),(2,6),(3,4), w7, I26 slack2, L0,t3,w'4.
v=(2,0),(2,6),(4,7), w7,I32 slack8,L3,t3,w'5.
v=(2,0),(2,8),(5,6), w9,I52 slack12,L0,t5,w'4.
v=(4,0),(2,6),(3,4), w9,I44 slack4,L0,t1,w'8.
Outside interval strict t1 example v=(2,0),(−2,4),(1,2), w5,w'3,I16 slack4.
All 19 sharp family m2..20 give exact target by raw count. Five hypothetical b2 boundary vectors g=4,7,10,13,16, v=(g,0),(5g+1,8g+1),(1,2) each have actual width exactly 4g, not 4g+1 (as analytical contradiction predicts). This is actual negative evidence against width-bound-only arithmetic candidate, not target counterexample.
```js
let D=(a,b)=>a[0]*b[1]-a[1]*b[0];function hull(P){P.sort((a,b)=>a[0]-b[0]||a[1]-b[1]);let cross=(a,b,c)=>D([b[0]-a[0],b[1]-a[1]],[c[0]-a[0],c[1]-a[1]]),lo=[],hi=[];for(let p of P){while(lo.length>=2&&cross(lo.at(-2),lo.at(-1),p)<=0)lo.pop();lo.push(p)}for(let p of P.slice().reverse()){while(hi.length>=2&&cross(hi.at(-2),hi.at(-1),p)<=0)hi.pop();hi.push(p)}return lo.slice(0,-1).concat(hi.slice(0,-1))}function wd(v){let w0=Math.min(v.reduce((s,a)=>s+Math.abs(a[0]),0),v.reduce((s,a)=>s+Math.abs(a[1]),0)),w=w0;let d=Math.abs(D(v[0],v[1])),p0=Math.floor(w0*(Math.abs(v[0][1])+Math.abs(v[1][1]))/d),q0=Math.floor(w0*(Math.abs(v[0][0])+Math.abs(v[1][0]))/d);for(let p=-p0;p<=p0;p++)for(let q=-q0;q<=q0;q++)if(p||q)w=Math.min(w,v.reduce((s,a)=>s+Math.abs(p*a[0]+q*a[1]),0));return w}let V=[[[2,0],[2,6],[3,4]],[[2,0],[2,6],[4,7]],[[2,0],[2,8],[5,6]],[[4,0],[2,6],[3,4]],[[5,0],[-4,6],[3,4]],[[6,0],[-3,9],[3,5]]];for(let m=2;m<=20;m++)V.push([[m+1,-m-1],[m,m],[1,0]]);for(let g of [4,7,10,13,16])V.push([[g,0],[5*g+1,8*g+1],[1,2]]);let points=0,rows=[];for(let v of V){let p=hull(Array.from({length:8},(_,mask)=>v.reduce((s,a,i)=>mask>>i&1?[s[0]+a[0],s[1]+a[1]]:s,[0,0]))),w=wd(v),I=0;for(let x=Math.min(...p.map(a=>a[0]));x<=Math.max(...p.map(a=>a[0]));x++)for(let y=Math.min(...p.map(a=>a[1]));y<=Math.max(...p.map(a=>a[1]));y++){points++;if(p.every((a,i)=>{let b=p[(i+1)%p.length];return D([b[0]-a[0],b[1]-a[1]],[x-a[0],y-a[1]])>0}))I++}rows.push({v,w,I,slack:w%2?I-(w*w-1)/2:null})}text({cases:V.length,points,first:rows.slice(0,6),sharp:rows.slice(6,25).every(t=>t.slack===0),boundary:rows.slice(25),fails:rows.filter(t=>t.slack!==null&&t.slack<0)})
```
Output cases30, points45272, sharp true, boundary widths [16,28,40,52,64], fails[].
Source comparison inherits previous primary Mahler/Minkowski, Codenotti–Freyer and Cools–Lemmens citations. New weighted integer support reduction and exact strict boundary family, not general area result or firstness claim.


## Frozen dependency 7
# Complete odd-width bound for CS integer hexagons with at least one primitive generator
Mathematical theorem, 2026-12-24. This closes all gcd triples (g,h,1), using the two previously frozen packets earlier proof component (lattice-width-hexagon-one-primitive-scoped-20261224.md) (small widths/common interval) and earlier proof component (lattice-width-hexagon-two-primitive-edges-20261224.md) (h=1). It does NOT close all CS hexagons: previous gcd min≥3 complete, but intermediate gcd min2 cases remain. No general CS or firstness claim.

Notation as preceding: generators (g,0),(hp,ha),(q,b), g≥h≥2, primitive short rays (p,a),(q,b), a,b>0. Determinant-one cases previously settled, so assume a,b,c=|pb−qa|≥2. Set B=ha,C=h c,A=g(B+b)+C,S=g+h+1. Pick I=A−g−h. Target area gap A−w²/2≥g+h−1/2. For odd w, harmonic deficit H=1/[1/(gB)+1/(gb)+1/C]≤A−w²/2 with parity implies sufficient H>g+h−5/2. The previous scoped packet proves all odd w≤2g+1, and common-interval slopes all w≤4g+1. A successful adjacent merge of any pair preserves width and weakly decreases I, hence prior parallelogram theorem resolves. Assume selected short-pair merge fails. Its integer direction witness supplies r≥1, gr≤w−1 and C r≥B+h b. Thus
C(w−1)≥g(B+h b)=A−C+g(h−1)b,
C w≥A+g(h−1)b≥w²/2+g(h−1)b
by prior Minkowski–Mahler area lower. In particular C≥w/2, and g/C≤1/[w/(2g)+(h−1)b/w]≤sqrt(g/[2(h−1)b]).
Also a merge of long and primitive edge (primitive determinant b) preserves width whenever (B+C)/b≥w: choose their signs so remaining middle ray outside open cone, and every cancellation integer functional has remaining weighted projection magnitude ≥(B+C)/b by determinant-coordinate formula. This is a distinct alternative merge, not repeating the failed short pair.

Write w=2g+t, positive odd t where needed.

## 1. b=2, all slopes and widths
Normalize primitive short to (1,2) by integer shear. Then B=ha, C=h|2p−a|. Actual support inequalities:
w≤B+2 (vertical),
w≤g+1+|B−C|/2 (min of horizontal and (1,−1)),
w≤2g+C ((2,−1)).
For w≤2g−1 previous direct result; otherwise t≥1. Then B≥2g+t−2,C≥t, |B−C|≥2g+2t−2.
If C≥B, (B+C)/2≥B+g+t−1≥3g+2t−3≥w since g+t≥3. Thus long+primitive merge preserves.
If B≥C and t≥g+1, (B+C)/2≥C+g+t−1≥g+2t−1≥w, same merge.
If B≥C and t≤g, area gap≥(g+1)C−t²/2. For t1 C≥h (nonzero multiple h) gives ≥g+h−1/2. For t≥3, C≥t and t≤g≤2g−1, concavity of (g+1)t−t²/2 on [3,2g−1] gives minimum 3g−3/2 (each endpoint equal), at least target. This proves b2 fully.

## 2. All straddling slopes
If short primitive slopes p/a,q/b do not lie in one closed unit interval with integer endpoints, shear integer strictly between them to opposite signs. Put P=|hp|≥h,Q=|q|≥1. Then P+Q≥w−g=g+t and C=bP+B Q. Prior t1 result; assume t≥3.
For b≥4, B≥2h≥4, so C≥min(B,b)(g+t)≥4(g+t). Reciprocal H/g denominator D0=1/B+1/b+g/C<1/(2h)+1/2. Hence H>2gh/(h+1)>g+h−5/2: difference lower increases with g≥h, minimum at g=h is 1/2+2/(h+1)>0.
For b=3, B≥w−3≥2g. C≥3(P+Q)+(B−3)Q≥3(g+t)+B−3. Then B+C≥3(g+t)+2B−3≥3w whenever g≥3 since 2B≥4g≥3g+3. Long+primitive merge preserves. If g=h=2, B≥6 likewise; remaining B=4, t=3 (w≤7), C≥16, so H≥1/(1/8+1/6+1/16)>3/2=g+h−5/2. b2 already closed. This completes all straddling slope cases.

## 3. Large width common interval with b≥6
Only need w>4g+1, but this branch uses no slope restriction. Then g/C<1/2 by weighted failed-merge+Mahler inequality above. Also g/C≤sqrt(g/[12(h−1)]) for b≥6. Thus reciprocal H/g denominator D0≤1/(2h)+1/6+min(1/2,sqrt(g/[12(h−1)])).
If g≥2h, D0<2/3+1/(2h), yielding H>6gh/(4h+3)>g+h−5/2. At g=2h difference is 5/2−9h/(4h+3)>0, slope positive.
If h≤g≤2h, h≥4, use sqrt(x/12)≤(3/20)(x+1) for x>0 (square: 108(x+1)²−400x>0). D0≤1/(2h)+1/6+(3/20)(g/(h−1)+1). This is affine in g. Target reciprocal R=g/(g+h−5/2) is concave in g for h≥4, so endpoint checks suffice. At g=h multiply R−D0 upper by 60h(h−1)(4h−5); obtain 8h³−24h²+175h−150>0 for h≥4. At g=2h multiply by 60h(h−1)(6h−5); obtain 18h³−121h²+235h−150>0, value 6 at h4, derivative 54h²−242h+235>0 for h≥4 (second derivative positive). For h2,3 the crude D0<11/12,5/6, respectively, both <R (R>1 for h2, R≥6/7 for h3). Therefore H>threshold. 

## 4. Large common interval b=3
Normalize q=1 by shear and x-reflection if necessary (q=2→1, reorient long vector). Thus 0≤p≤a, D=h(3p−a) signed,C=|D|, t≥2g+3. Common interval width bound gives B+b≥2g+2t, so B≥2g+2t−3≥6g+3. Failed short merge+Mahler gives C≥ceil(w/2)≥2g+2.
Functionals (1,0),(2,−1) give B+D≥3g+3t−3, |B−2D|≥3t−3.
If D≤0, B+C≥3g+3t−3+2C≥3w (2C≥3g+3), long+primitive merge preserves.
If D≥0 and B−2C≥3t−3, B+C≥3C+3t−3≥3w, same merge.
Otherwise 2C−B≥3t−3 ⇒ C≥g+(5t−6)/2>6g. Then reciprocal H/g denominator <1/3+1/6+1/(6g+3)=1/2+1/(6g+3). So H>2g−4g/(6g+5)>g+h−5/2.

## 5. Large common interval b=4
Normalize q=1 (q=3 reflection); D=h(4p−a), C=|D|, B≥2g+2t−4≥6g+2, t≥2g+3. Actual functionals (1,0),(2,−1),(3,−1) give
B+D≥4(g+t−1),
|B−D|≥2t−4,
|B−3D|≥4(t−g−1).
And C≥g+(t+1)/2≥2g+2.
If D≤0, B+C≥4g+4t−4+2C≥4w, long+primitive merge.
If D≥0 and B−3C≥4(t−g−1), merge preserves whenever C≥3g+1 (in particular t≥4g+3). Otherwise t≤4g+1. Then A=g(B+4)+C≥(3g+1)C+4gt−4g². Substitute C≥g+(t+1)/2:
A−w²/2≥−3g²+(5g+1)/2+(7g+1)t/2−t²/2.
Concave on [2g+3,4g+1]; endpoints 2g²+8g−5/2 and 3g²+4g+1/2, above g+h−1/2.
If instead 3C−B≥4(t−g−1), then from |B−C|≥2t−4:
- B−C≥2t−4 implies C≥3t−2g−4≥4g+5, B≥8g+7.
- C−B≥2t−4 implies C≥B+2t−4≥10g+4.
Either gives reciprocal H/g denominator <1/2+1/B with B≥6g+2; hence H>2g−4g/(B+2)>threshold.

## 6. Large common interval b=5: final case
Normalize q=1 or2 (q4,q3 reflected); D=h(5p−qa) signed, C=|D|, B≥2g+2t−5≥6g+1. If C≥10g/3, reciprocal H/g denominator ≤1/B+1/5+3/10=1/B+1/2, so H≥2g−4g/(B+2)>threshold. Else C<10g/3. Since C≥w/2, we have 2g+3≤t<14g/3.
For q1: horizontal gives B+D≥5(g+t−1), so B≥5g+5t−5−C>5g/3+5t−5. Then A−w²/2>−g²/3+3gt−t²/2+C. Concave base on t∈[2g,14g/3] has endpoints 11g²/3 and 25g²/9, above g+h−1/2 for g≥2.
For q2: actual functionals (1,0),(2,−1),(3,−1) give
2B+D≥5(g+t−2),
|B−2D|≥5(t−1),
|B+3D|≥5(t−g−1).
If D≥0: 2C−B cannot ≥5(t−1) because C<10g/3,B≥6g+1. Thus B≥5t−5+2C. Area gap≥3gt−2g²−t²/2+(2g+1)C. Concave base endpoints at 2g,14g/3 are 2g² and 10g²/9, above target.
If D≤0 and B−3C≥5(t−g−1), then A≥(3g+1)C+5gt−5g². C≥g+(t+1)/2 implies gap≥−4g²+(5g+1)/2+(9g+1)t/2−t²/2. Quadratic base on [2g,14g/3] has endpoints 3g² and 55g²/9, enough.
Otherwise D≤0 and 3C−B≥5(t−g−1). Combine B+2C≥5(t−1) to obtain C≥2t−g−2. Horizontal gives B≥(5g+5t−10+C)/2. Thus A−w²/2≥1.5gt−t²/2+2t−2g−2. Since C<10g/3 implies t<13g/6+1<3g for g≥2, first term t(3g−t)/2 positive; remainder ≥2g+4>g+h−1/2. All cases closed.

Together preceding scoped proof and current cases 1–6 exhaust all gcd(g,h,1), h≥2. Combined with all (g,1,1) theorem, every CS integer hexagon with at least one primitive edge and odd width satisfies I≥(w²−1)/2. Infinite equality examples already in earlier packets. The only outstanding gcd regime for entire CS hexagon theorem is shortest length 2, with both other lengths≥3 and outside previously closed gcd ratio bands (unless alternative merge/harmonic bounds apply). General polygons with more than six vertices also remain open.

## Actual fresh checks
40 actual weighted hulls, 22 odd-width, 16 odd widths >4g+1, 162,502 candidate strict lattice points, zero violations. Direct actual hull/point membership not Pick. Five explicit odd large-width failed-short-merge examples (w,w',I), each from targeted primitive short denominator:
b6 q1: (2,0),(10,14),(1,6), (11,6,82).
b3 q1: (2,0),(14,22),(1,3), (11,9,66).
b5 q1: (2,0),(14,22),(1,5), (13,7,98).
b5 q2: (2,0),(14,22),(2,5), (11,9,76).
b4 q1: (2,0),(16,22),(1,4), (11,7,90).
Independent exact verifier:
```js
let D=(a,b)=>a[0]*b[1]-a[1]*b[0];function hull(P){P.sort((a,b)=>a[0]-b[0]||a[1]-b[1]);let cross=(a,b,c)=>D([b[0]-a[0],b[1]-a[1]],[c[0]-a[0],c[1]-a[1]]),lo=[],hi=[];for(let p of P){while(lo.length>=2&&cross(lo.at(-2),lo.at(-1),p)<=0)lo.pop();lo.push(p)}for(let p of P.slice().reverse()){while(hi.length>=2&&cross(hi.at(-2),hi.at(-1),p)<=0)hi.pop();hi.push(p)}return lo.slice(0,-1).concat(hi.slice(0,-1))}function wd(v){let w0=Math.min(v.reduce((s,a)=>s+Math.abs(a[0]),0),v.reduce((s,a)=>s+Math.abs(a[1]),0)),w=w0;let d=Math.abs(D(v[0],v[1])),p0=Math.floor(w0*(Math.abs(v[0][1])+Math.abs(v[1][1]))/d),q0=Math.floor(w0*(Math.abs(v[0][0])+Math.abs(v[1][0]))/d);for(let p=-p0;p<=p0;p++)for(let q=-q0;q<=q0;q++)if(p||q)w=Math.min(w,v.reduce((s,a)=>s+Math.abs(p*a[0]+q*a[1]),0));return w}let V=[[[2,0],[10,14],[1,6]],[[2,0],[14,22],[1,3]],[[2,0],[14,22],[1,5]],[[2,0],[14,22],[2,5]],[[2,0],[16,22],[1,4]],[[4,0],[21,33],[1,2]],[[2,0],[-2,4],[1,2]],[[3,0],[-3,9],[2,3]],[[4,0],[-4,12],[3,5]],[[7,0],[-5,15],[2,7]]];for(let [g,h] of [[3,2],[4,3],[7,4],[9,7],[15,11]])for(let b of [2,3,4,5,6,7])V.push([[g,0],[h*8,h*13],[1,b]]);let points=0,rows=[];for(let v of V){let p=hull(Array.from({length:8},(_,mask)=>v.reduce((s,a,i)=>mask>>i&1?[s[0]+a[0],s[1]+a[1]]:s,[0,0]))),w=wd(v),I=0;for(let x=Math.min(...p.map(a=>a[0]));x<=Math.max(...p.map(a=>a[0]));x++)for(let y=Math.min(...p.map(a=>a[1]));y<=Math.max(...p.map(a=>a[1]));y++){points++;if(p.every((a,i)=>{let b=p[(i+1)%p.length];return D([b[0]-a[0],b[1]-a[1]],[x-a[0],y-a[1]])>0}))I++}rows.push({v,w,I,slack:w%2?I-(w*w-1)/2:null})}text({cases:V.length,odd:rows.filter(t=>t.slack!==null).length,points,large:rows.filter(t=>t.slack!==null&&t.w>4*t.v[0][0]+1).length,first:rows.slice(0,10),fails:rows.filter(t=>t.slack!==null&&t.slack<0)})
```
Output cases40 odd22 points162502 large16 fails[].
Limited targeted sample search for large odd width with failed merge and harmonic criterion insufficient found none, not proof or evidence of no such case; analytic proof above includes these branches.

Primary prior comparison: Codenotti–Freyer (2024) *Lattice reduced and complete convex bodies*, DOI10.1112/jlms.12982, Cools–Lemmens (2017) fixed lattice width inclusion-minimal polygons arXiv:1702.01131, classical Minkowski and Mahler planar area bound as earlier packets. The new sufficient inequalities combine actual integer support widths and weighted determinant failed-merge witness with polar deficit, not a new continuum width-area inequality. Fresh exact phrase searches did not identify this odd-width integer hexagon interior theorem. No historical firstness claim.


## Frozen dependency 8
# Complete sharp odd-width interior count for all centrally symmetric lattice hexagons
Mathematical theorem, 2026-12-24. Final gcd-minimum-two case closes the exact hexagon problem. Does not claim polygons with ≥8 vertices. Dependencies (all complete author proofs; independent control appended):
- earlier proof component (lattice-width-odd-parallelogram-interior-20261224.md) (odd parallelogram bound);
- earlier proof component (lattice-width-unimodular-edge-merge-20261224.md) (unimodular adjacent merge and alternative direct bound);
- earlier proof component (lattice-width-hexagon-polar-deficit-20261224.md) (polar deficit, all gcd min≥3);
- earlier proof component (lattice-width-hexagon-length-two-bands-20261224.md) (gcd(g,2,2) and near-balanced bands; remaining regime now closed below);
- earlier proof component (lattice-width-hexagon-two-primitive-edges-20261224.md), earlier proof component (lattice-width-hexagon-one-primitive-scoped-20261224.md), earlier proof component (lattice-width-hexagon-one-primitive-complete-20261224.md) (all gcd min1).

Theorem. For each odd integer w≥3, the minimum number of interior lattice points of a full-dimensional centrally symmetric integer hexagon of lattice width w is exactly (w²−1)/2. Width1 is impossible for a genuine integer hexagon: any nonzero integer functional has nonzero dot product with at least two of its three nonparallel generator directions and hence width≥2. (Earlier result gives all even width CS minimum w²/2−w+1, but does not assert even width hexagon equality for all even widths.)

Proof of outstanding gcd minimum 2:
Let generator lengths g≥h≥2,k=2. Case h=2 already proved. Thus h≥3. Any primitive determinant-one pair already covered, so assume all three primitive determinants≥2. Normalize largest primitive ray to horizontal; generators v1=(g,0),v2=(hp,ha),v3=(2q,2b), a,b positive primitive vertical coordinates (orientation chosen so shorts adjacent and above horizontal ray). Write B=ha,D=2b,C=2h|pb−qa|. Thus B≥2h,D≥4,C≥4h. A=g(B+D)+C, S=g+h+2, I=A−g−h−1. Odd width implies I even, target even. Direct desired area gap A−w²/2≥g+h+1/2. Polar deficit lemma gives H=1/[1/(gB)+1/(gD)+1/C]≤A−w²/2. By parity it suffices H>g+h−3/2. Whenever either merge of adjacent weighted edge generators preserves width, prior parallelogram result suffices, since I weakly decreases under merge (area drop ≥ product of edge lengths; half-boundary drop ≤ sum lengths−1). In particular assume merge of shorts fails. Then previous exact integer witness gives r=|horizontal functional coefficient|≥1, gr≤w−1 and C r≥2h(a+b)=2B+hD. Consequently
C(w−1)≥g(2B+hD)=A−C+g(B+(h−1)D)
⇒ Cw≥A+g(B+(h−1)D)≥A+g(B+D)=2A−C
⇒ C(w+1)≥2A≥w²,
using prior area bound. Since C integer, C≥w (w²/(w+1)=w−1+1/(w+1)), and because C even and w odd, C≥w+1. This universal failed-merge strengthening is the key gcd2 bridge.

If w≤2g−1, vertical width B+D≥w, so I≥g(w−1)+C−h−1≥(w²−1)/2+C−h−1≥target. Otherwise write w=2g+t, odd t≥1.

### 1. Large widths w>4g+1
Then C≥w+1>4g, so g/C<1/4. If D=4, B≥w−4≥4g−1, giving reciprocal H/g denominator <1/2+1/(4g−1); hence H>2g−4g/(4g+1)>g+h−3/2. If D≥6, denominator <1/(2h)+1/6+1/4=1/(2h)+5/12, hence H>12gh/(5h+6)>g+h−3/2. Last difference increases with g≥h; at g=h its numerator after multiplication by 5h+6 is 2h²−(9/2)h+9>0. Thus all large widths closed.

Hence remaining t∈[1,2g+1].

### 2. Primitive determinant b=2 with shortest weighted edge
Normalize v3=(2,4) by integer shear. Thus C=2h|2p−a|. Actual lattice functionals vertical, horizontal/(1,−1), and (2,−1) give
w≤B+4,
w≤g+2+|B−C/2|/2,
w≤2g+C/2.
So B≥2g+t−4,C≥2t, |B−C/2|≥2g+2t−4.
An alternative merge of longest and length2 short rays (primitive determinant2) preserves width if (B+C/2)/2≥w: choose signs so remaining primitive ray outside open cone; any cancellation functional has remaining weighted projection magnitude≥h(a+c)/2=(B+C/2)/2 by exact determinant-coordinate formula.
- C/2≥B: B+C/2≥2B+2g+2t−4≥6g+4t−12≥2w whenever g+t≥6. Exceptions t1,g3 or4, h≥3,h≤g, all in previous near-balanced gcd2 band 6(g−h)²<g+h+12 (note g=h or difference1).
- B≥C/2,t≥g+2: sum B+C/2≥C+2g+2t−4≥2g+4t−4≥2w, merge preserves.
- B≥C/2,t≤g+1: A=g(B+4)+C≥2g²+2gt+(g/2+1)C. Gap≥(g/2+1)C−t²/2≥(g/2+1)(2g+t+1)−t²/2. Concave in t∈[1,g+1], both endpoints equal g²+3g+3/2≥g+h+1/2. Direct target.
All b2 cases closed.

### 3. Straddling slopes for b≥3
If the two short primitive slopes p/a,q/b are not in a common closed integer-endpoint unit interval, shear an integer strictly between them to make signs opposite. Set P=|hp|,Q=|2q|. Horizontal functional gives P+Q≥g+t, and C=D P+B Q≥min(B,D)(g+t)≥6(g+t). Since B≥2h≥6,D≥6, reciprocal H/g denominator <1/(2h)+1/6+1/6=1/(2h)+1/3. Hence H>6gh/(2h+3)>g+h−3/2. Difference increases with g≥h; at g=h numerator is 2h²−3h+9/2>0.

### 4. Common unit interval, b≥3, medium widths
Shear to 0≤p≤a,0≤q≤b. Let A0=B+D. Horizontal (1,0),(1,−1) give A0=2g+2t+L with L≥0; define d=h(2p−a),e=2(2q−b). Then |d+e|≤L, |d|+|e|≥t from (2,−1), and 2C=|D d−B e|. Area gap is gL−t²/2+C.
- t=1,L≥1: C≥w+1=2g+2 gives gap≥3g+3/2≥g+h+1/2. If L=0 then d+e=0, both nonzero (otherwise shorts parallel), |d|=|e|≥h, C≥h A0/2=h(g+1), so gap≥h(g+1)−1/2≥g+h+1/2.
- t=3,L<t: d,e opposite nonzero, |d|≥h,|e|≥2. Necessarily a,b≥3 (primitive denominator 2 in interval implies numerator1 and corresponding d/e=0). Thus B≥3h,D≥6 and C=(D|d|+B|e|)/2≥6h. When L≥1, gap≥g−9/2+6h≥g+h+1/2 since h≥3. When L=0, |d|=|e|≥h, C≥h A0/2=h(g+3), gap≥h(g+3)−9/2≥target.
- 5≤t≤2g+1,L<t: d,e opposite nonzero, and min(B,D)≥6. Thus
C≥[A0 t−|B−D| L]/4≥[A0 t−(A0−12)L]/4.
Area gap≥gt/2+L(g/2−t/4−L/4+3). Concave in L∈[0,t]; endpoint values gt/2≥g+h+1/2 and gt−t²/2+3t (concave in t∈[5,2g+1], both endpoint values 5g+5/2≥target).
- L≥t, t≤2g−1: area gap≥gt−t²/2+C≥g−1/2+C≥g+h+1/2 since C≥2h≥h+1.
- L≥t,t=2g+1: gap≥−g−1/2+C≥−g−1/2+(w+1)=3g+3/2≥target.
All cases exhausted. With previous min=1 and min≥3 theorems, every CS integer hexagon of odd width has required lower bound.

### Sharp actual hexagon for every odd w≥3
For m≥1,w=2m+1, use generators (1,1),(m−1,m),(m+1,−m). This splits the earlier sharp odd-width primitive parallelogram generator a=(m,m+1) into two primitive generators of determinant1; b=(m+1,−m) remains primitive. Split cannot decrease any directional width by triangle inequality; original parallelogram width w, and horizontal width remains w. All directions distinct; area increases by 1 since other pair contributions add, so A=(w²+1)/2+1, Bboundary=6, I=(w²−1)/2. True six vertices even m1. This proves exact minimum.

### Independent fresh raw controls
56 actual polygons: 6 explicit failed-short-merge examples covering straddle,b2,t3,Lminor,large,Llarge, 30 additional fixed length-two gcd/primitive-ray examples, and 20 actual sharp hexagon family m1..20. Integer convex hull by subset sums, exact width with dual inverse finite bound, direct strict lattice interior membership (not Pick). 43 odd cases, 78,055 point candidates, zero violations, all 20 sharp family exact.
First examples (generators; w,width after short merge,I):
(6,0),(-3,6),(4,10); 13,7,140.
(6,0),(-6,9),(2,4); 13,10,110.
(6,0),(3,9),(6,10); 15,13,128.
(6,0),(3,9),(8,14); 17,13,158.
(6,0),(-6,9),(16,22); 27,16,452.
(6,0),(3,9),(12,22); 17,13,218.
```js
let D=(a,b)=>a[0]*b[1]-a[1]*b[0];function hull(P){P.sort((a,b)=>a[0]-b[0]||a[1]-b[1]);let cross=(a,b,c)=>D([b[0]-a[0],b[1]-a[1]],[c[0]-a[0],c[1]-a[1]]),lo=[],hi=[];for(let p of P){while(lo.length>=2&&cross(lo.at(-2),lo.at(-1),p)<=0)lo.pop();lo.push(p)}for(let p of P.slice().reverse()){while(hi.length>=2&&cross(hi.at(-2),hi.at(-1),p)<=0)hi.pop();hi.push(p)}return lo.slice(0,-1).concat(hi.slice(0,-1))}function wd(v){let w0=Math.min(v.reduce((s,a)=>s+Math.abs(a[0]),0),v.reduce((s,a)=>s+Math.abs(a[1]),0)),w=w0;let d=Math.abs(D(v[0],v[1])),p0=Math.floor(w0*(Math.abs(v[0][1])+Math.abs(v[1][1]))/d),q0=Math.floor(w0*(Math.abs(v[0][0])+Math.abs(v[1][0]))/d);for(let p=-p0;p<=p0;p++)for(let q=-q0;q<=q0;q++)if(p||q)w=Math.min(w,v.reduce((s,a)=>s+Math.abs(p*a[0]+q*a[1]),0));return w}let V=[[[6,0],[-3,6],[4,10]],[[6,0],[-6,9],[2,4]],[[6,0],[3,9],[6,10]],[[6,0],[3,9],[8,14]],[[6,0],[-6,9],[16,22]],[[6,0],[3,9],[12,22]]];for(let [g,h] of [[7,4],[8,4],[9,5],[11,6],[13,7],[16,9]])for(let [p,a,q,b] of [[3,7,1,2],[2,5,1,3],[-2,5,3,7],[5,11,4,13],[1,3,8,17]])V.push([[g,0],[h*p,h*a],[2*q,2*b]]);for(let m=1;m<=20;m++)V.push([[1,1],[m-1,m],[m+1,-m]]);let points=0,rows=[];for(let v of V){let p=hull(Array.from({length:8},(_,mask)=>v.reduce((s,a,i)=>mask>>i&1?[s[0]+a[0],s[1]+a[1]]:s,[0,0]))),w=wd(v),I=0;for(let x=Math.min(...p.map(a=>a[0]));x<=Math.max(...p.map(a=>a[0]));x++)for(let y=Math.min(...p.map(a=>a[1]));y<=Math.max(...p.map(a=>a[1]));y++){points++;if(p.every((a,i)=>{let b=p[(i+1)%p.length];return D([b[0]-a[0],b[1]-a[1]],[x-a[0],y-a[1]])>0}))I++}rows.push({v,w,I,slack:w%2?I-(w*w-1)/2:null})}text({cases:V.length,odd:rows.filter(t=>t.slack!==null).length,points,first:rows.slice(0,6),allSharp:rows.slice(36).every(t=>t.slack===0),fails:rows.filter(t=>t.slack!==null&&t.slack<0)})
```
Output cases56 odd43 points78055 allSharp true fails[].
Sources: earlier packets cite classical planar Mahler/Minkowski bound, Meyer–Reisner 2011, Codenotti–Freyer 2024 DOI10.1112/jlms.12982 continuous reduced lattice bodies, Cools–Lemmens arXiv:1702.01131 inclusion-minimal fixed lattice width. Fresh closest primary Cslovjecsek–Malikiosis–Naszódi et al., *Computing the covering radius of a polytope with an application to lonely runners*, arXiv:2009.12080, §4 uses planar width/covering-radius inequalities on zonotopes; no odd width interior-point sharp theorem located. Fresh exact phrase searches did not find exact result. Historical firstness unconfirmed. 


## Frozen dependency 9
# Exact CS lattice octagon total count and same-width opposite-vertex reduction
Mathematical theorem 2026-12-24. Major transfer of quantitative Doignon–Bell–Scarf/parity to planar lattice width. Previous full odd hexagon theorem earlier proof component (lattice-width-hexagon-odd-interior-final-20261224.md) and earlier parallelogram theorem are required for general odd interior consequence. Independent control appended. No firstness claim for the known Helly theorem or its reduction.

Theorem 1 (same-width deletion). Let P be full-dimensional centrally symmetric lattice polygon in Z² with 2k vertices, k≥4. Then some opposite pair of vertices can be deleted, taking convex hull of the others, without decreasing lattice width. Iterating yields a same-width centrally symmetric lattice polygon on 4 or 6 of the original vertices. The proof actually works for arbitrary real CS polytopes in dimension d, yielding at most 2(2^d−1) vertices, but this wider dimension bound is a standard type of quantitative Helly consequence, not claimed novel.

Proof via published quantitative Doignon–Bell–Scarf. Write center c and pairs c±z_i/2, z_i∈Z² (difference of original opposite lattice vertices). Lattice width w=min_{u∈Z²\{0}} max_i|u·z_i|. The bounded polyhedron Q={u∈R²: z_i·u≤w−1,−z_i·u≤w−1 for i=1..k} contains exactly one integer point 0. Bounded because z_i span R². Aliev–Bassett–De Loera–Louveaux, *A Quantitative Doignon–Bell–Scarf Theorem*, arXiv:1405.2480, Theorem 1 gives a subsystem of ≤c(2,1) inequalities preserving the exact set of integer points, with Theorem 2 establishing c(2,1)=2(2²−1)=6 (primary PDF lines 45–65, pages1–2, checked). If every opposite vertex-pair deletion decreases width, for each i there exists u_i≠0 integer satisfying |u_i·z_j|≤w−1 for j≠i and |u_i·z_i|≥w. Choose its sign positive on z_i; it satisfies even the opposite inequality −z_i·u_i≤w−1, but violates z_i·u_i≤w−1. Its negative witnesses necessity of the other signed inequality. Thus all 2k inequalities individually necessary, impossible for 2k≥8. Therefore a pair is deletable without lowering width. Remaining vertices stay extreme, center unchanged, full-dimensional since width w>0, and lattice, so iteration works. This is an explicit prior theorem application; no new quantitative Helly theorem claim.

Independent short self-contained symmetric parity argument. Assume all pairs essential; take witnesses u_i with |z_j·u_i|<w for j≠i, M_i=|z_i·u_i|≥w. Consider symmetric bodies R(b)={u:|z_i·u|≤b_i}, b_i∈[w,M_i], constrained to have no nonzero integer point in interior. Feasible at b_i=w; feasible parameter set compact, as excluded integer u gives closed condition max_i(|z_i·u|−b_i)≥0. Maximize sum b_i. For each i there exists nonzero integer witness u'_i tight on one signed ith facet and strict for all j≠i: if b_i=M_i, original u_i works. Otherwise, maximality implies increasing b_i by any sufficiently small positive amount within cap admits a new nonzero interior integer point. The enclosing R(M) bounded, so only finitely many possible integer witnesses; along a sequence of increments tending to0 choose one repeating. It is strict on all other inequalities (fixed), and exactly tight on ith pair by limiting and original exclusion. Orient to positive ith sign. For different pairs i≠j, midpoint (u'_i+u'_j)/2 lies in interior of R(b), because for every signed inequality at least one of the two points is strict and neither violates. If the witnesses share parity modulo2, this midpoint is integer and nonzero (antipodality impossible since each tight on its own pair and strict on other). Therefore all witnesses have distinct parity. None has zero parity, since midpoint with 0 then gives nonzero integer in interior. There are only 3 nonzero parity classes in Z² (2^d−1 generally). Thus k≤3 contradiction. This is the symmetric specialization of the familiar facet-expansion/parity method in quantitative Helly literature; source strongly credited.

Theorem 2 (full odd interior consequence). For any full-dimensional CS lattice polygon of odd lattice width w, choose same-width CS parallelogram or hexagon Q⊂P by Theorem1. Every interior lattice point of Q is interior to P, since Q full-dimensional and Q⊂P. By prior exact lower theorems for parallelograms and hexagons, I(P)≥I(Q)≥(w²−1)/2. The earlier primitive tilted parallelogram attains for every odd w≥1. Thus exact general CS odd interior minimum is (w²−1)/2. This consequence relies on the earlier hexagon proof included here; theorem1 itself independent.

Theorem 3 (exact octagon total count). For every integer w≥3, the minimum number N=|P∩Z²| of lattice points in a CS lattice octagon with width w is ceil(w²/2)+7. Proof: Theorem1 removes an opposite pair to a true hexagon Q with width w. Opposite nonadjacent corner triangles have disjoint interiors and each lattice area≥1/2, so A(P)≥A(Q)+1. If w even, strict Mahler area inequality for hexagons gives A(Q)≥w²/2+1 (integer area). If w odd, earlier hexagon interior bound I≥(w²−1)/2 and B(Q)≥6 give by Pick A(Q)=I+B/2−1≥ceil(w²/2)+1. Thus A(P)≥ceil(w²/2)+2. B(P)≥8 and Pick total formula N=A+B/2+1 yield lower. Explicit sharp octagon:
- even w=2m≥4: previous primitive sharp parallelogram generators a=(m,1−m), b=(m,m+1), det abs2m². Split a into (1,−1),(m−1,2−m), b into (1,1),(m−1,m). Each internal split det1, all cross determinants strictly same sign (direct: 2,2m−1,2m−3,2(m−1)²), all four primitive and distinct directions. Hence area +2. Split cannot decrease any directional width by triangle inequality, and horizontal width remains2m, so width exactly w. B=8, A=w²/2+2, N=w²/2+7.
- odd w=2m+1≥3: previous primitive sharp parallelogram generators a=(m,m+1), b=(m+1,−m). Split a into (1,1),(m−1,m), b into (1,−1),(m,1−m). Internal det magnitudes1, cross all same negative sign, explicit determinants −2,1−2m,1−2m,−(2m²−2m+1) (all negative). All primitive, distinct directions also m1. Area+2 to ceil(w²/2)+2, width retained by horizontal sum w and split triangle inequality. B8, N=ceil(w²/2)+7. Moreover I=ceil(w²/2)−1=(w²−1)/2, exact odd octagon interior min. Width below3 impossible for four nonparallel generators because any nonzero integer functional is nonzero on ≥3 rays.
General lower (not sharpness claim): every CS 2k-gon (k≥2) has area≥ceil(w²/2)+k−2, N≥ceil(w²/2)+2k−1 by repeated deletion (each step costs integer area≥1) and parallelogram/hexagon base. Exact for k2,3,4; larger k tightness not proved.

Independent actual direct controls. Constructed sharp octagons w3..40, checked actual convex hull 8 vertices, direct exact vertex functional width, and direct total lattice point membership. All 38 attain formula. Additionally 48 CS zonotopes with 4..9 generators from deterministic LCG nonparallel vectors; all verify general lower, odd interior lower, and a width-preserving sequence reducing to 6 vertices. 365 exact width deletion checks, 206 successful deletions, no failure. Negative sharpness of pair count: v=(2,0),(2,3),(1,3) hexagon, width5, deleting any pair gives widths3,3,4 (up to order). Thus sometimes 3 pairs necessary, prior explicit equality obstruction.
```js
let D=(a,b)=>a[0]*b[1]-a[1]*b[0];function hull(P){P.sort((a,b)=>a[0]-b[0]||a[1]-b[1]);let cross=(a,b,c)=>D([b[0]-a[0],b[1]-a[1]],[c[0]-a[0],c[1]-a[1]]),lo=[],hi=[];for(let p of P){while(lo.length>=2&&cross(lo.at(-2),lo.at(-1),p)<=0)lo.pop();lo.push(p)}for(let p of P.slice().reverse()){while(hi.length>=2&&cross(hi.at(-2),hi.at(-1),p)<=0)hi.pop();hi.push(p)}return lo.slice(0,-1).concat(hi.slice(0,-1))}function zone(v){return hull(Array.from({length:1<<v.length},(_,mask)=>v.reduce((s,a,i)=>mask>>i&1?[s[0]+a[0],s[1]+a[1]]:s,[0,0])))}function width(P){let z=P.slice(0,P.length/2).map((a,i)=>[a[0]-P[i+P.length/2][0],a[1]-P[i+P.length/2][1]]),w0=Math.min(Math.max(...z.map(a=>Math.abs(a[0]))),Math.max(...z.map(a=>Math.abs(a[1])))),w=w0;let a=z[0],b=z[1],d=Math.abs(D(a,b));let p0=Math.floor(w0*(Math.abs(a[1])+Math.abs(b[1]))/d),q0=Math.floor(w0*(Math.abs(a[0])+Math.abs(b[0]))/d);for(let p=-p0;p<=p0;p++)for(let q=-q0;q<=q0;q++)if(p||q)w=Math.min(w,Math.max(...z.map(a=>Math.abs(p*a[0]+q*a[1]))));return w}function count(P){let n=0,I=0;for(let x=Math.min(...P.map(a=>a[0]));x<=Math.max(...P.map(a=>a[0]));x++)for(let y=Math.min(...P.map(a=>a[1]));y<=Math.max(...P.map(a=>a[1]));y++){let s=P.map((a,i)=>{let b=P[(i+1)%P.length];return D([b[0]-a[0],b[1]-a[1]],[x-a[0],y-a[1]])});if(s.every(t=>t>=0))n++;if(s.every(t=>t>0))I++}return [n,I]}let bad=[],sharp=0,checks=0,steps=0,largest=0,minPairs={};function shrink(P){let w=width(P),k=P.length/2;while(k>3){let j;for(let i=0;i<k;i++){let Q=P.filter((a,l)=>l!==i&&l!==i+k);checks++;if(width(Q)===w){j=i;P=Q;break}}if(j===undefined){bad.push(["no deletion",P,w]);return}steps++;k--}minPairs[k]=(minPairs[k]||0)+1;return P}for(let w=3;w<=40;w++){let m=Math.floor(w/2),V=w%2?[[1,1],[m-1,m],[1,-1],[m,1-m]]:[[1,-1],[m-1,2-m],[1,1],[m-1,m]],P=zone(V),[n,I]=count(P),W=width(P);if(P.length!==8||W!==w||n!==Math.ceil(w*w/2)+7)bad.push(["sharp",w,P,W,n]);else sharp++;shrink(P)}let seed=123456789;function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}let total=0;for(let k=4;k<=9;k++)for(let t=0;t<8;t++){let V=[];while(V.length<k){let a=[rand(11)-5,rand(11)-5];if(a[0]===0&&a[1]===0||V.some(b=>D(a,b)===0))continue;V.push(a)}let P=zone(V),w=width(P),[n,I]=count(P),Q=shrink(P);largest=Math.max(largest,w);total++;if(n<Math.ceil(w*w/2)+2*k-1)bad.push(["count",V,w,n]);if(w%2&&I<(w*w-1)/2)bad.push(["interior",V,w,I]);if(Q&&width(Q)!==w)bad.push(["width",V])}let H=zone([[2,0],[2,3],[1,3]]),hw=width(H),deletions=[];for(let i=0;i<3;i++)deletions.push(width(H.filter((a,j)=>j!==i&&j!==i+3)));text({sharp,total,checks,steps,largest,minPairs,hexControl:{hw,deletions},bad})
```
Output sharp38 total48 checks365 steps206 largest28 minPairs{3:86} hexControl{hw:5,deletions:[3,3,4]} bad[].

Prior comparison:
- Aliev, Bassett, De Loera, Louveaux (2017), exact quantitative DBS c(n,1)=2(2^n−1), Theorems 1–2 in https://arxiv.org/pdf/1405.2480 , exact primary source. This is the decisive known theorem used, and our self-contained parity proof is a symmetric specialization of its approach.
- Codenotti–Freyer 2024, *Lattice reduced and complete convex bodies*, DOI10.1112/jlms.12982, Theorem1.4/3.2 bound on vertices of continuously lattice-reduced bodies. Their theorem by itself only guarantees continuous reduction, not explicitly original vertex deletion. Their proof is closely related via parity.
- Cools–Lemmens arXiv:1702.01131 Theorem2.4 classifies inclusion-minimal lattice polygons at fixed width, at most six vertices. Their reduction need not preserve central symmetry or original opposite pairs; this is why symmetric DBS specialization is useful. Primary source checked.
- Existing exact odd interior and exact fixed-octagon total formulas not found in targeted search. No historical priority or publication claim. General fixed-vertex counts k≥5 sharpness and even-width octagon interior minima remain open.
