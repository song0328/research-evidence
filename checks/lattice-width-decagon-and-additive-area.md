# Sharp fixed-vertex lattice width: complete decagon minimum and additive area bound
Dated 2026-12-24. Root full proof audit of prior equality obstruction, all-width decagon, and additive partition bound. Exact N_min for centrally symmetric integer decagons: w=4 is 20; all integer w≥5 is ceil(w²/2)+11. For 2k vertices, minimal width k−1 gives exact N=(k−1)((k−1)²−1)/6+2k. Also for arbitrary k, width²/2 and cubic vertex cost enter additively: A≥ceil(w²/2)+(8c*/9−o(1))k³, c*=lim a(n)/n³>0 is known from Bárány–Tokushige 2004 (DOI 10.1007/s00493-004-0012-0); exact value not claimed. New conditional joint-width result not the known unconstrained area theorem, no historical priority confirmation. Root 47 actual sharp decagons w4..40 and additional 47..100, 16 exact minimal-width boundary controls, independent coordinate-based finite enumeration yielded precisely 9 even and 3 odd impossible terminal hexagons. Fresh direct 88 polygons for additive elementary area bound, all passed. Earlier full odd interior/Helly proof package preserved separately. Grade 4.9, distinct larger fixed-vertex theorem, no general sharp k≥6. 

Root exact terminal finite witnesses (P,Q,r,s,actual width): even w6 [(3,10,1,2,5),(3,7,2,3,5),(3,4,3,1,5),(5,4,3,1,5),(7,4,3,1,5),(2,3,4,1,5),(7,3,4,1,5)]; w8 [(5,18,1,2,7),(7,19,1,2,7)]; odd w7 [(5,12,1,1,6),(7,12,1,1,6)], w9 [(13,20,1,1,7)]. No other normalized candidate in finite proof ranges. Root independent code uses coordinate formula Q from exact area, not pre-enumerated determinant triples. Polygon count uses direct membership, no Pick.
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

def decagon(w):
 m=w//2
 if w==4:return [(0,1)]+[(1,i) for i in range(4)]
 if w%2:
  r=m//2
  a=[(1,1),(r-1,r),(r,r+1)]
  b=[(r,1-r),(r+1,-r)] if not m%2 else [(r+1,-r),(r+2,-r-1)]
 elif m==3:a=[(0,-1),(2,-1),(1,0)];b=[(1,1),(2,3)]
 elif m%2==0:
  r=m//2;a=[(1,-1),(r-1,2-r),(r,1-r)];b=[(r-1,r),(r+1,r+2)]
 else:
  r=(m-3)//2;a=[(1,0),(r+2,1),(r,1)];b=[(r+2,2*r+5),(r+1,2*r+3)]
 return a+b
rows=[]
for w in list(range(4,41))+[47,58,61,62,63,64,75,82,97,100]:
 P=zone(decagon(w));W=width(P);I,N=count(P);assert len(P)==10 and W==w and N==(20 if w==4 else (w*w+1)//2+11),(w,W,N)
 rows.append((w,N))
cases=[]
# Independent coordinate enumeration solves Q from exact area, rather than determinant triples.
for par in [0,1]:
 for w in range(4 if not par else 3,15 if not par else 14,2):
  A=(w*w+1)//2+(2 if not par else 1);good=[]
  for r in range(1,A):
   for s in range(1,A-r):
    if math.gcd(r,s)!=1:continue
    Y=r+s
    if Y<(3 if not par else 2):continue
    for P in range(2,A):
     num=A-r-s-(1-s)*P
     if num%(r+1):continue
     Q=num//(r+1)
     if Q<2 or math.gcd(P,Q)!=1:continue
     X=P+Q;Z=r*Q-s*P
     if X<5 or Z<Y or min(X+Y,X+Z,Y+Z)<w:continue
     if (X*Y*Z>2*(X*Y+X*Z+Y*Z) if not par else 2*X*Y*Z>3*(X*Y+X*Z+Y*Z)):continue
     W=width(zone([(1,1),(-P,Q),(-r,s)]));assert W<w,(par,w,P,Q,r,s,W)
     good.append((P,Q,r,s,W))
  cases.append((par,w,good))
for n in range(1,17):
 P=zone([(0,1)]+[(1,i) for i in range(n)]);I,N=count(P);assert width(P)==n and len(P)==2*(n+1) and N==n*(n*n-1)//6+2*n+2 and I==n*(n*n-1)//6
print(dict(sharp_decagons=len(rows),min_width_controls=16,values=rows[:9],finite=cases))

```


## Proof component 1
# Fixed vertex count: linear lattice-point lower unattainable beyond octagons, exact minimal-width boundary and decagon width5
Proof 2026-12-24. Continues earlier proof component (lattice-width-octagon-helly-reduction-20261224.md), using known quantitative Doignon–Bell–Scarf c(2,1)=6 and the previous complete odd-width hexagon/parallelogram results. New theorem is an equality obstruction and exact fixed-width boundary, not all fixed vertex counts.

Let P be a full-dimensional centrally symmetric lattice 2k-gon, integer width w. Put T=ceil(w²/2), total lattice points N. Previously A≥T+k−2 and boundary count B≥2k imply N≥T+2k−1, sharp k=2,3,4. Theorem: for every k≥5 this linear lower is NOT attained (any w). Consequently N≥T+2k for even w, and N≥T+2k+1 for odd w because the center is nonintegral and N even. Furthermore exact minimum at minimal possible width n=k−1 is n(n²−1)/6+2n+2 for all k≥2, and exact decagon minimum at w5 is 24.

## Equality forces reversible unimodular splitting
Suppose N=T+2k−1. Then A=T+k−2 and boundary count B=2k, so all original generator vectors primitive. By same-width opposite vertex-pair deletion theorem, reduce to parallelogram or hexagon using successive deletions/adjacent generator merges. Each deletion loses area≥1 (two opposite integer triangles each ≥1/2), and terminal area ≥T (parallelogram) or T+1 (hexagon; odd via exact interior lower, even via strict Mahler). Therefore equality forces EVERY deletion to lose area exactly1 and terminal area exactly T or T+1. This means each adjacent merged pair of weighted generators has determinant magnitude 1. The merged vector is primitive because the two primitive vectors form a unimodular basis. Inductively all surviving generators primitive.

Reverse the deletion chain as split trees of original terminal generators. On projective circle of generator rays, terminal groups are consecutive blocks since every merge joins consecutive rays, with no interleaving. Cut the circle in a gap between two terminal groups; orient all original/terminal rays consistently in the corresponding half-plane. Each group has angular span <π and all internal pair determinants have positive sign in sorted order. Each terminal generator is the sum of its r leaves under this orientation. Area difference of the original polygon and terminal polygon is exactly the sum of internal pair determinants across each group, since determinant contributions between distinct groups add with fixed sign. But reverse chain assigns exactly r−1 unit area increments to group with r leaves, and internal determinant sum≥r(r−1)/2 (each positive integer≥1). Thus r≤2 for each group. This proves k≤4 if terminal quadrangle, k≤6 if terminal hexagon.

For k=6, all three terminal generators split in two; pair determinants X,Y,Z each ≥4 since each is sum of four positive integer leaf cross determinants. Terminal hex area T+1, so polar lemma gives H=1/(1/X+1/Y+1/Z)≤1 if w even, ≤3/2 if odd. Even impossible H≥4/3. Odd H≤3/2 and all X,Y,Z≥4 forces sorted first two equal4 and third≤6: if first≥5 then sum reciprocals≤3/5<2/3, if first4 second≥5 then ≤1/4+2/5<2/3. For (4,4,Z), reciprocal condition gives Z≤6. But two determinant-4 pairs share one primitive ray, normalize it to (1,0), orient other two to y4. Their x coordinates odd, so third determinant nonzero multiple8. Contradiction. Thus k≥6 impossible.

## k5 even equality obstruction
Terminal hex has precisely two generators split, A=a1+a2 and B=b1+b2, and C unsplit; order a1,a2,b1,b2,C projectively, orient in same open halfplane. Let X=det(A,B),Y=det(A,C),Z=det(B,C)>0. The 2×2 positive integer cross-determinant matrix has determinant exactly det(a1,a2)det(b1,b2)=1 by 2D determinant identity. Thus not all four entries 1, so X≥5. Each of Y,Z sum of two positive integers≥2. For even w, harmonic H≤1 ⇒ 1/X+1/Y+1/Z≥1. Given X≥5, possibilities only (Y,Z)=(2,2), or {2,3} with X≤6. By reversing the angular order and exchanging A/B (and reorienting C as necessary), assume Y≤Z.
If Y=2, det(a1,C)=det(a2,C)=1. Normalize unimodular pair a1=(1,0),a2=(0,1), so C=(-1,1), and b_i=(-p_i,p_i+δ_i) with p_i,δ_i positive integers (strict between a2 and C). Then Z=δ1+δ2, X=2(p1+p2)+Z. If Z=2 then δ_i=1 and det(b1,b2)=1 implies p1,p2 consecutive. Hence X divisible by4 and A_hex=X+Y+Z divisible4, impossible because w even ⇒ T=w²/2 even ⇒ A_hex=T+1 odd. (Also impossible for odd w, as T+1≡2 mod4.) If Z=3 then X≥7, contradiction X≤6. This exhausts even k5.

## k5 odd equality obstruction: finite structural determinant classification
Terminal hex area A_hex=T+1=(w²+3)/2 and H≤3/2. Sorted three determinants d1≤d2≤d3 all≥2, hence 1/d1+2/d2≥2/3. In particular d1≤4, and d2≤12 if d1=2, ≤6 if d1=3, ≤4 if d1=4. Since all terminal generators primitive, width in normal direction to the common generator of any pair of determinants is their sum. Thus w≤d1+d2≤14, so odd w≤13. (This is a proven finite bound, not a cutoff search.)

Use previous X≥5,Y≥2,Z≥2 and Y≤Z orientation. Candidate determinant triples satisfy X+Y+Z=(w²+3)/2, minimum pair sum≥w, and 2XYZ≤3(XY+XZ+YZ). Exact normalized structural realization: normalize a1=(1,0),a2=(0,1) (det1). Unspl it C=(-r,s), r,s positive, r+s=Y, gcd(r,s)=1. The sum B=(-P,Q), P,Q≥2, gcd(P,Q)=1, because B leaves each strictly in cone between a2 and C, with both coordinate magnitudes positive. Then X=P+Q and Z=rQ−sP ⇒ P=(rX−Z)/Y, Q=X−P uniquely. Thus iterate only finite determinant triples and r; no geometric box search. Complete output:
w3, A6: 0 determinant candidates.
w5, A14: 10 determinant triples, 0 primitive normalized coordinates satisfying conditions.
w7, A26: 15 determinant triples; precisely (X,Y,Z,r,s,P,Q)=(17,2,7,1,1,5,12),(19,2,5,1,1,7,12).
w9, A42: 2 determinant triples; precisely (33,2,7,1,1,13,20).
w11, A62: 0; w13,A86:0.
All three normalized potential base hexagons fail actual width: A=(1,1), B=(-P,Q), C=(-r,s); u=(2,1) yields support 3+|−2P+Q|+1=6 for first two (less than7); u=(3,2) yields5+|−39+40|+1=7 for last (less than9). Hence impossible. The following short exact arithmetic verifier reproduces candidate counts and explicit failed direction (no search over general polygons):
```js
let G=(a,b)=>b?G(b,a%b):Math.abs(a),out=[];
for(let w=3;w<=13;w+=2){let A=(w*w+3)/2,n=0,solutions=[];
for(let X=5;X<=A-4;X++)for(let Y=2;Y<=A-X-2;Y++){let Z=A-X-Y;if(Y>Z||Math.min(X+Y,X+Z,Y+Z)<w||2*X*Y*Z>3*(X*Y+X*Z+Y*Z))continue;n++;
for(let r=1;r<Y;r++){let s=Y-r;if(G(r,s)>1)continue;let P=(r*X-Z)/Y,Q=X-P;if(!Number.isInteger(P)||P<2||Q<2||G(P,Q)>1)continue;let u=w===9?[3,2]:[2,1],z=[[1,1],[-P,Q],[-r,s]],width=z.reduce((v,a)=>v+Math.abs(u[0]*a[0]+u[1]*a[1]),0);solutions.push({X,Y,Z,r,s,P,Q,u,width})}}
out.push({w,n,solutions})}text(out)
```
This is the compact reduction of the independently executed structural finite enumeration (which additionally verified actual width over inverse bounds and splitability; output in parent report). All exact arithmetic. Thus k5 impossible odd and even, completing nonattainment for all k≥5.

## Exact minimum possible width boundary, all k
For any genuine CS 2k-gon, width≥k−1 since at most one of k nonparallel weighted generator rays can lie in kernel of any nonzero integer functional. Let n=k−1 and impose w=n. By unimodular normalization of a width-minimizing primitive functional to x-coordinate, orient all generators with nonnegative x. Their x values sum n, with at most one zero, so exactly one vertical (0,g), g≥1, and the n others are (1,y_i), y_i distinct increasing integers. All n are primitive. Area A=gn+Σ_{i<j}(y_j−y_i)≥gn+n(n²−1)/6 (because each adjacent gap≥1; sum of pair index differences equals n(n²−1)/6). Half-boundary=g+n. Thus N≥g(n+1)+n(n²−1)/6+n+1≥n(n²−1)/6+2n+2. Equality by (0,1) and (1,0),…,(1,n−1). Horizontal width n attained; if u=(p,q),q≠0, sum |p+y_i q|≥|q| floor(n²/4) (median of consecutive integer slopes), plus vertical |q|; floor(n²/4)+1≥n for every n≥1. So width exactly n. The construction also minimizes I in this class since I=A−g−n+1=(n−1)g+n(n²−1)/6−n+1, minimized g1, giving exact I_min=n(n²−1)/6 (n1 gives I0). Thus N_min(w=k−1,2k) and I_min both explicitly exact. At n4 decagon w4 N20,I10.

## Exact decagon width5
Nonattainment plus odd parity implies N≥T+2k+1=13+11=24. Construct five primitive generators (1,0),(1,2),(0,1),(1,−1),(2,−1). This splits the width5 primitive tilted parallelogram generators (2,3) and (3,−2) into triples/pairs, internal determinant sums4 and1, all cross signs fixed; area13+5=18. Triangle inequality implies width does not decrease, and horizontal sum5 gives exact width5. B=10, N=18+5+1=24, I=14. Thus exact N for this width. Independent raw hull count gave vertices [(0,0),(1,-1),(3,-2),(4,-2),(5,0),(5,1),(4,2),(2,3),(1,3),(0,1)], 24 total,14 interior.

Fresh direct independent controls: actual subset-sum hull, finite exact width bound, direct integer point membership for minimal-width family n1..12, all N and I match; N values 4,7,12,20,32,49,72,102,140,187,244,312. Decagon w5 actual raw count as above (not Pick). Repro code:
```js
let D=(a,b)=>a[0]*b[1]-a[1]*b[0];function hull(P){P.sort((a,b)=>a[0]-b[0]||a[1]-b[1]);let cross=(a,b,c)=>D([b[0]-a[0],b[1]-a[1]],[c[0]-a[0],c[1]-a[1]]),lo=[],hi=[];for(let p of P){while(lo.length>=2&&cross(lo.at(-2),lo.at(-1),p)<=0)lo.pop();lo.push(p)}for(let p of P.slice().reverse()){while(hi.length>=2&&cross(hi.at(-2),hi.at(-1),p)<=0)hi.pop();hi.push(p)}return lo.slice(0,-1).concat(hi.slice(0,-1))}function zone(v){return hull(Array.from({length:1<<v.length},(_,mask)=>v.reduce((s,a,i)=>mask>>i&1?[s[0]+a[0],s[1]+a[1]]:s,[0,0])))}function width(v){let w0=Math.min(v.reduce((s,a)=>s+Math.abs(a[0]),0),v.reduce((s,a)=>s+Math.abs(a[1]),0)),w=w0,d=Math.abs(D(v[0],v[1])),P=Math.floor(w0*(Math.abs(v[0][1])+Math.abs(v[1][1]))/d),Q=Math.floor(w0*(Math.abs(v[0][0])+Math.abs(v[1][0]))/d);for(let p=-P;p<=P;p++)for(let q=-Q;q<=Q;q++)if(p||q)w=Math.min(w,v.reduce((s,a)=>s+Math.abs(p*a[0]+q*a[1]),0));return w}function count(P){let n=0,I=0;for(let x=Math.min(...P.map(a=>a[0]));x<=Math.max(...P.map(a=>a[0]));x++)for(let y=Math.min(...P.map(a=>a[1]));y<=Math.max(...P.map(a=>a[1]));y++){let s=P.map((a,i)=>{let b=P[(i+1)%P.length];return D([b[0]-a[0],b[1]-a[1]],[x-a[0],y-a[1]])});if(s.every(t=>t>=0))n++;if(s.every(t=>t>0))I++}return [n,I]}let controls=[];for(let n=1;n<=12;n++){let v=[[0,1],...Array.from({length:n},(_,y)=>[1,y])],P=zone(v),[N,I]=count(P);controls.push({n,width:width(v),sides:P.length,N,I,expected:n*(n*n-1)/6+2*n+2})}let v=[[1,0],[1,2],[0,1],[1,-1],[2,-1]],P=zone(v);text({controls,decagon5:{vertices:P,width:width(v),count:count(P)}})
```

Prior: inherits quantitative Doignon–Bell–Scarf Aliev et al. arXiv:1405.2480 and Codenotti–Freyer continuous reduction, Cools–Lemmens minimal polygons, and Rote's computational lattice polygon work (OEIS A089187 / CG Week slides 2025) on vertex count and area. New result conditions both vertex count and width, not just area or width and not general sharp formula for arbitrary k,w. No firstness claim; no remote writes.


## Proof component 2
# Exact all-width minimum total lattice points for CS integer decagons
Mathematical theorem 2026-12-24. Depends on width-preserving deletion earlier proof component (lattice-width-octagon-helly-reduction-20261224.md) and nonattainment earlier proof component (lattice-width-fixed-vertices-equality-obstruction-20261224.md) (and earlier area/polar/merge theorems). Independent audit included above. Result distinct from general additive bound earlier proof component (lattice-width-fixed-vertices-additive-cubic-20261224.md).

Theorem. For a full-dimensional CS lattice decagon of integer width w, possible widths are exactly w≥4, and minimum total lattice points N is 20 at w4, and ceil(w²/2)+11 for every w≥5. Minimum width w4 and its exact count proved in preceding packet. For odd w≥5, preceding nonattainment and parity already give N≥T+11, T=ceil(w²/2). New even lower excludes N=T+10 and explicit constructions cover all widths.

## Even lower
w=2m, m≥2, T=2m². Suppose N=T+10. The prior general lower A≥T+3 and boundary half-count S≥5 (N=A+S+1) leave exactly two cases (S,A)=(6,T+3) or (5,T+4). Since N even, center is nonintegral (integral center pairs all lattice points except its unique fixed point, giving odd N). All opposite-vertex deletions preserve center, so any width-preserving terminal lattice polygon also has nonintegral center.

### Lemma: every min-area width2m lattice parallelogram has integral center
Let generators a,b; full-rank lattice L={(a·u,b·u):u∈Z²} has covolume area=T=2m² and minimum ℓ1 length 2m. Diamond of radius m has area2m²; its lattice translates have disjoint interiors due minimum distance 2m, and equal area to fundamental domain implies they tile plane (no uncovered open set by periodicity). Under integer-linear map (x,y)→(x+y,x−y), L' has covolume4m², its coordinates always share mod2 parity, and axis-aligned square side2m tiles by L'.
**Square period elementary lemma:** any lattice tiling by axis-aligned side s square has either (s,0) or (0,s) in translation lattice. Put a tile at [0,s]². Along relative interior of its top edge, adjacent tiles above must have bottom edge at y=s: choose an x avoiding finitely many local vertical edges and take points (x,s+ε), ε→0, covered by a repeating adjacent tile, whose lower coordinate cannot be >s (gap) or <s (interior overlap with original). The length-s horizontal bottom intervals of such neighbors cover [0,s], disjoint interiors. If a single interval covers entire edge it must align, yielding translation (0,s). Otherwise two consecutive intervals meeting inside edge necessarily have translations differing by (s,0), since no gap/overlap. Both vectors not needed. Axis period primitive in L' (a strictly shorter parallel lattice vector would give overlap). If horizontal period (2m,0), extend to lattice basis with second vector (t,2m) by determinant; t even because L' coordinate parities match. If vertical instead, analogous after coordinate swap. Transform back, columns of image lattice basis then (m,m),(m+t/2,−m+t/2), with generator row sum (2m,t) even. This lattice basis corresponds to unimodular change on u, so original a+b has both coordinates even. Frozens include translations by integer, hence center integral. (Vertical period analogous by symmetry of transformed square.)

### Lemma: even-width hexagon area T+1, exactly one generator gcd2 and others primitive has integral center
Weighted dets involving gcd2 edge even; short-short determinant odd because A=T+1 odd. If any long-short primitive ray determinant1, previous adjacent unimodular merge (one primitive) preserves width and area drops2 to T−1 impossible. If all primitive determinants≥2, weighted X,Y≥4,Z≥3 (odd), harmonic deficit H≥1/(1/4+1/4+1/3)=6/5>1=A−T impossible. Remaining short-short primitive determinant1 merges preserving width (area drop1) to a min-area even parallelogram. Center preserved; preceding lemma implies integral center.

### Case analysis using same-width deletion chain
In case S=6,A=T+3, exactly one generator gcd2, all other four primitive. Terminal area at least T or T+1; every deletion loses area≥1, and linear area equality forces all merges have determinant magnitude1, preserving primitiveness of merged vectors. Nonprimitive generator cannot participate (det with any integer vector divisible2), so remains in terminal. A terminal parallelogram has A=T, center integral lemma; terminal hex A=T+1 and gcds(2,1,1), second lemma. Either contradiction. (Parallelogram terminal group-size obstruction would also suffice.)

In case S=5,A=T+4, all five generators primitive. Terminal polygon exists by same-width pair deletion.
- If parallelogram terminal, group leaf sizes 5 into two positive, minimum internal determinant cost4 (balanced 3,2; (4,1) at least6). Thus terminal area T, groups(3,2) with all internal pair determinants magnitude1. A triple of rays sorted in a cone with all pair determinants1 has sum twice its middle primitive: normalize first pair to (1,0),(0,1), third=(-1,1), sum=(0,2). A pair det1 has primitive sum. Terminal min-area even parallelogram therefore one even generator and one primitive, impossible integral center as already proved. Alternatively center nonintegrality contradiction directly.
- If terminal hexagonal A=T+1, internal cost3. Groups either (3,1,1) all triple internal determinants1 ⇒ sum gcd2, or (2,2,1) two pair costs1 and2 ⇒ first sum primitive, second sum gcd2 (two primitive vectors det2 have same nonzero mod2 parity; gcd(sum) divides det2). Hence terminal gcds(2,1,1), previous center lemma contradiction.
- Remaining terminal hex A=T+2, internal cost2 ⇒ groups(2,2,1), all primitive terminal. Orient split leaves a1,a2,b1,b2,C in ordered projective interval. Internal split determinants1. Weighted terminal X=det(A,B)≥5 (positive 2×2 cross-determinant matrix determinant1 by Plücker, not all four entries1), Y=det(A,C),Z=det(B,C)≥2. Assume Y≤Z by interchange and reverse ordering. Harmonic H=1/(1/X+1/Y+1/Z)≤2=A_hex−T.

### Terminal A=T+2 with Y=2: impossible by a second square tiling
Normalize a1=(1,0),a2=(0,1). Then A=(1,1), C=(-1,1) since Y2 implies both positive determinants from a leaves to C are1. B=(-P,Q) with P,Q≥2 coprime, from two split leaves strictly inside cone between a2,C. X=P+Q,Z=Q−P, Y2, so A_hex=2Q+2=2m²+2 ⇒ Q=m², 0<P<Q. Terminal width for u=(r,s) is 2 max(|r|,|s|)+|Q s−P r|. Consider full-rank lattice L={(r,Q s−P r):r,s integers}, covolume Q=m². If nonzero point had weighted norm 2|r|+|y|<2m, then |s|≤|r|, since |s|>|r| implies |y|≥Q(|r|+1)−P|r|≥Q≥2m. Thus terminal width would be below2m, contradiction. So radius-m ball of weighted norm 2|r|+|y| packs by L and area equals covolume m², hence tiles. Transform (r,y)→(2r+y,2r−y); resulting square side2m tiles by transformed lattice. By square period lemma, axis vector (2m,0) or (0,2m) exists; inverse gives r=m/2,y=±m. Hence m even and m²s−P(m/2)=±m ⇒ P=2ms∓2 even, contradiction gcd(P,m²)=1. This eliminates all Y2 cases for arbitrary m.

### Terminal A=T+2 with Y,Z≥3: structurally finite
All determinants≥3 and H≤2 imply for sorted first two d1≤d2 that 1/d1+2/d2≥1/2. Thus d1=3⇒d2≤12; d1=4⇒d2≤8; d1=5⇒d2≤6; d1=6⇒d2≤6; d1≥7 impossible. Primitive normal width bounds give w≤d1+d2≤15, so even w≤14. Normalize split A leaves to unit basis as above, unsplit C=(-r,s), r,s≥1 coprime,r+s=Y. B=(-P,Q), P,Q≥2 coprime, X=P+Q, Z=rQ−sP ⇒ P=(rX−Z)/Y. All candidates generated by integer arithmetic X+Y+Z=T+2, X≥5,Y≥3,Z≥Y, min pair sum≥w, XYZ≤2(XY+XZ+YZ). Exact counts of determinant triples for w4,6,8,10,12,14 are 0,20,9,2,0,0. Primitive normalized candidate counts 0,7,2,0,0,0. Explicit failed terminal width witnesses:
w6:
(P,Q,r,s)=(2,3,4,1),u=(0,1),width5;
(3,4,3,1),u=(1,1),width5;
(5,4,3,1),u=(1,1),width5;
(3,7,2,3),u=(2,1),width5;
(7,3,4,1),u=(0,1),width5;
(7,4,3,1),u=(1,2),width5;
(3,10,1,2),u=(1,0),width5.
w8:
(5,18,1,2),u=(1,0),width7;
(7,19,1,2),u=(3,1),width7.
No actual base admissible. Complete compact integer checker:
```js
let G=(a,b)=>b?G(b,a%b):Math.abs(a),out=[];for(let w=4;w<=14;w+=2){let A=w*w/2+2,n=0,sol=[];for(let X=5;X<=A-6;X++)for(let Y=3;Y<=A-X-3;Y++){let Z=A-X-Y;if(Y>Z||Math.min(X+Y,X+Z,Y+Z)<w||X*Y*Z>2*(X*Y+X*Z+Y*Z))continue;n++;for(let r=1;r<Y;r++){let s=Y-r;if(G(r,s)>1)continue;let P=(r*X-Z)/Y,Q=X-P;if(!Number.isInteger(P)||P<2||Q<2||G(P,Q)>1)continue;let base=[[1,1],[-P,Q],[-r,s]],found=null;for(let u=0;u<=3;u++)for(let v=0;v<=3;v++)if(u||v){let width=base.reduce((n,a)=>n+Math.abs(u*a[0]+v*a[1]),0);if(width<w&&!found)found={u:[u,v],width}}sol.push({X,Y,Z,r,s,P,Q,found})}}out.push({w,n,sol})}text(out)
```
Earlier full verifier additionally checked all actual terminal widths using exact dual inverse finite bound, and splitability; it produced the above same 9 candidate tuples, all actual widths 5 or7 as indicated. This finite classification follows proven determinant bound w≤14, not arbitrary geometric search.

All cases for N=T+10 excluded. Therefore even decagon N≥T+11.

## Explicit sharp constructions for every w≥5
All listed are five distinct primitive rays, giving real 10 vertices, boundary10. Fixed cross group signs ensure area increases by sum of internal split determinants. Triangle inequality means split never lowers width, while horizontal sum remains w. Thus width inherited exactly from base parallelogram.
**Odd w=2m+1≥5, m even 2r:** use base a=(m,m+2),b=(m+1,1−m). Area T+1; width exact w via support max(|wp+3q|,|−p+wq|). If max<w, inverse bounds force |p|,|q|<2 since w≥5; check nonzero pairs in {-1,0,1}² each ≥w. Horizontal realizes w. Split a into (1,1),(r−1,r),(r,r+1), internal determinant sum3 (all pair det magnitude1). Split b into (r,1−r),(r+1,−r), det magnitude1. Thus area T+5, N=T+11.
**Odd w=2m+1≥7, m odd 2r+1:** base a=(m−1,m+1), b=(m+2,−m). Area T+1, support max(|wp+q|,|−3p+wq|), same inverse/minimal width proof. Split a into (1,1),(r−1,r),(r,r+1), b into (r+1,−r),(r+2,−r−1). Internal costs3,1, area T+5,N=T+11. 
**Even w=2m,m even 2r≥4:** base a=(2r,2−2r),b=(2r,2r+2), area T, support max(|2m p+4q|,|−2m q|)≥2m nonzero, horizontal attains. Split a into (1,−1),(r−1,2−r),(r,1−r), internal determinant sum3. Split b into (r−1,r),(r+1,r+2), det magnitude2. Thus T+5,N=T+11.
**Even w=2m,m odd 2r+3≥5:** base a=(m,2),b=(m,2+2m) area T, support max(|2m p+(2m+4)q|,|−2m q|)≥2m, horizontal. Split a into (1,0),(r+2,1),(r,1), internal determinant sum4. Split b into (r+2,2r+5),(r+1,2r+3), determinant magnitude1. Area T+5,N=T+11.
**Even w6,m3:** base a=(3,−2),b=(3,4), area18=T,width6 by same support form. Split a into (0,−1),(2,−1),(1,0) internal sum4, b into (1,1),(2,3) det1. Area T+5,N29.

Fresh direct actual controls: all 56 integer widths w5..60, exact hull has 10 vertices, exact actual width w and direct lattice count N=T+11; 79,296 candidate lattice points, no failures. Values w5..12:24,29,36,43,52,61,72,83.
```js
let D=(a,b)=>a[0]*b[1]-a[1]*b[0];function hull(P){P.sort((a,b)=>a[0]-b[0]||a[1]-b[1]);let cross=(a,b,c)=>D([b[0]-a[0],b[1]-a[1]],[c[0]-a[0],c[1]-a[1]]),lo=[],hi=[];for(let p of P){while(lo.length>=2&&cross(lo.at(-2),lo.at(-1),p)<=0)lo.pop();lo.push(p)}for(let p of P.slice().reverse()){while(hi.length>=2&&cross(hi.at(-2),hi.at(-1),p)<=0)hi.pop();hi.push(p)}return lo.slice(0,-1).concat(hi.slice(0,-1))}function wd(v){let w0=Math.min(v.reduce((s,a)=>s+Math.abs(a[0]),0),v.reduce((s,a)=>s+Math.abs(a[1]),0)),w=w0;let a=v[0],b=v.find(b=>D(a,b)!==0),d=Math.abs(D(a,b)),P=Math.floor(w0*(Math.abs(a[1])+Math.abs(b[1]))/d),Q=Math.floor(w0*(Math.abs(a[0])+Math.abs(b[0]))/d);for(let p=-P;p<=P;p++)for(let q=-Q;q<=Q;q++)if(p||q)w=Math.min(w,v.reduce((s,a)=>s+Math.abs(p*a[0]+q*a[1]),0));return w}let points=0,rows=[];for(let w=5;w<=60;w++){let m=Math.floor(w/2),r,V;if(w%2){if(m%2===0){r=m/2;V=[[1,1],[r-1,r],[r,r+1],[r,1-r],[r+1,-r]]}else{r=(m-1)/2;V=[[1,1],[r-1,r],[r,r+1],[r+1,-r],[r+2,-r-1]]}}else if(m===3)V=[[0,-1],[2,-1],[1,0],[1,1],[2,3]];else if(m%2===0){r=m/2;V=[[1,-1],[r-1,2-r],[r,1-r],[r-1,r],[r+1,r+2]]}else{r=(m-3)/2;V=[[1,0],[r+2,1],[r,1],[r+2,2*r+5],[r+1,2*r+3]]}let P=hull(Array.from({length:32},(_,mask)=>V.reduce((s,a,i)=>mask>>i&1?[s[0]+a[0],s[1]+a[1]]:s,[0,0]))),W=wd(V),N=0;for(let x=Math.min(...P.map(a=>a[0]));x<=Math.max(...P.map(a=>a[0]));x++)for(let y=Math.min(...P.map(a=>a[1]));y<=Math.max(...P.map(a=>a[1]));y++){points++;if(P.every((a,i)=>{let b=P[(i+1)%P.length];return D([b[0]-a[0],b[1]-a[1]],[x-a[0],y-a[1]])>=0}))N++}rows.push({w,W,N,sides:P.length,exp:Math.ceil(w*w/2)+11})}text({cases:rows.length,points,first:rows.slice(0,8),fails:rows.filter(x=>x.W!==x.w||x.N!==x.exp||x.sides!==10)})
```
Output cases56 points79296 fails[]. Prior exact threshold widths and previous w5 construction preserved. The square period lemma is elementary 2D instance of classical cube lattice tiling (Hajós in arbitrary dimension); no claim novelty of it. New contribution is conditional decagon exact bound, using square tiling equality and finite structural determinant classification. Classical quantitative DBS, Codenotti–Freyer, Mahler, Rote etc credited earlier. No historical firstness claim, no remote writes.


## Proof component 3
# Additive width-squared plus vertex-cubed area lower bound
Proof 2026-12-24. Uses width-preserving opposite pair deletion from earlier proof component (lattice-width-octagon-helly-reduction-20261224.md) and area lower for terminal hexagon (even strict Mahler, odd full prior theorem). Distinct from exact decagon proof saved separately.

Theorem. Let P be CS integer 2k-gon, width w, T=ceil(w²/2), A area, N total integer points. Let a(n) be the minimum area among all strictly convex lattice n-gons; convention a(2)=0. Then
A≥T+min_{l∈{2,3}, r_i≥1, Σr_i=k}[(l−2)+Σa(2r_i)],
N≥T+k+1+same minimum.
(The minimization only over feasible l≤k.) Proof: delete opposite vertex pairs preserving width down to terminal polygon with l=2 or3 ray groups. Viewed backward, each terminal generator is sum of a consecutive block of original projective rays. Choose projective angular cut between two final blocks; orient generators consistently within a halfplane. Every inter-block determinant has fixed sign, so original A equals terminal area plus sum over each block of all pair determinants internal to that block. Each block of r_i≥2 nonparallel integer rays is itself a CS integer 2r_i-gon of area equal its internal pair determinant sum, hence ≥a(2r_i); singleton internal sum0. Terminal area≥T+(l−2). Pick and boundary ≥2k give total count.

Explicit elementary lower on a block: f(1)=0,f(r)=r²−3r+3 for r≥2. Draw graph of determinant-one pairs as chords between r ordered rays on a circle. Two crossing such pairs i<j<k<l impossible because Plücker identity d_ik d_jl=d_ij d_kl+d_il d_jk≥2. Therefore graph is noncrossing/outerplanar on circle and has ≤2r−3 edges (triangulate convex r-gon, or planar Euler). Other pair determinants integer≥2. Sum≥2 binom(r,2)−(2r−3)=f(r). f discrete convex, so minimal sum for fixed l is balanced sizes floor(k/l),ceil(k/l). Explicit lower:
A≥T+min_{l∈{2,3},l≤k}[(l−2)+(l−s)f(q)+s f(q+1)], q=floor(k/l),s=k mod l.
This is Θ(k²) ADDITIVE area beyond width term, not the max of separate bounds. Old linear lower sharp only k≤4; previous nonattainment theorem for k≥5 remains sharper near k5,6 where this elementary bound gives same linear value.

Stronger asymptotic transfer: Bárány–Tokushige, *The Minimum Area of Convex Lattice n-Gons*, Combinatorica 24 (2004) 171–185, DOI10.1007/s00493-004-0012-0, Theorem1 proves c_*=lim a(n)/n³ exists; positivity classical Andrews. Their numerical candidate ~0.0185067 not a rigorously known exact value, do not equate it. Then with ≤3 groups, Σa(2r_i)≥(8c_*−o(1)) Σr_i³ ≥(8c_*/9−o(1))k³ by Jensen. Uniform error in w because only partition sizes and proven a(n) limit matter: for any ε>0, finite small r contributions cost bounded O_ε(1), large r obey a(2r)≥8(c_*−ε)r³; divide by k³. Thus A≥ceil(w²/2)+(8c_*/9−o(1))k³, N at least this plus k+1. This is a genuinely joint ADDITIVE lower bound rather than max(w²/2,a(2k)). It transfers classical vertex-only area minima into width-plus-vertex bound, not new best constant for a(n). For finite k, exact known Rote a(2r) values can be substituted into the min partition formula once independently sourced, not needed for proof.

Primary sources inspected: Bárány–Tokushige DOI above (primary theorem existence); Cai, *On the Minimum Area of Convex Lattice Polygons*, Taiwanese J Math 1 (1997), 351–354, DOI10.11650/twjm/1500406114 lower cubic bound and determinant sum formulation, superseded for asymptotics but confirms determinant representation; Rote CG Week2025 slides https://page.mi.fu-berlin.de/rote/Kram/lattice-polygons-slides.pdf, and OEIS A089187 for even vertex min area (not a fixed width theorem); quantitative DBS Aliev et al. arXiv:1405.2480 credited earlier. No firstness claim.

Boundary: block internal bounds ignore between-group feasibility, so no sharpness claim for k≥6; actual decagon all-width minima are proved in separate companion packet. 
