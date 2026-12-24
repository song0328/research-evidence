# Root independent audit: full necessary-condition regime for Kurz divisible additive codes

2026-12-24 18:08 KST. Primary source [Kurz, Divisible additive codes, arXiv:2611.41770v2](https://arxiv.org/html/2611.41770v2), Theorem 5.17 (necessary semigroup for 1≤j≤q, h≥j+2), Corollary 5.18 (strict minimal generators, excludes j=q,h=j+2), Lemma 5.20 and Corollary 5.21(a), Remark E.2 explicitly leaves generator realizations open. We close existence for this entire specified regime, with previously proved boundary redundancy; not all divisible additive codes or j>q, h<j+2. Historical priority unconfirmed. Existing polynomial multiplicity subspaces known in Guruswami–Kopparty, Explicit Subspace Designs; lifted graph line partition known. New combination of these interfaces removes all remaining maximal-g obstructions.

Root proof independently checked:

* Nonzero polynomials degree ≤ j have at most j roots counted with multiplicity. For each i=2,...,j−1 and E_i≤q−1, choose distinct evaluation points, require divisibility by (X−t)^(j−i), giving subspace dim i+1. At fixed point t, at most mult_t(p) different exponent requirements can hold. Thus total high-dimensional load ≤ r(p)≤j without any characteristic/derivative assumption.
* U of degree≤j−2 has dim j−1 and complement dim2. Choose T with no base-field eigenvalue (multiplication by element outside base field, or block irreducible degrees 2/3). L_x=span((x,1,0),(Tx,0,1)); each exterior vector (v,u,w) has exactly one x from invertibility of uI+wT, no nonzero U vector belongs to a line. Thus projectively disjoint partition, every retained line can be used twice (multisets allowed).
* q≥j+2: all lines usable; 2q^(j−1)≥[j]_q. q=j or j+1: exclude graph lines containing any polynomial point with r≥q−1. Every retained projective point has r≤q−2 hence high+two≤q; omitted/inner points high≤j≤q. Every projective bad point has unique monic representative. For q=j, r≥j−1 implies fully split degree j−1 or j since any leftover factor has degree≤1 and lies over F_q. For q=j+1 only fully split degree j. Exact counts B=C(q+j−2,j−1)+C(q+j−1,j) or C(q+j−1,j). In either case B≤4^j. For j≥8, q≥8, q^(j−1)≥128·4^(j−1), and [j]_q≤8q^(j−1)/7. Thus q^(j−1)−ceil([j]_q/2)≥3q^(j−1)/7−1>4^j. At most B lines removed; enough for E1≤[j]_q, even odd E1. This is symbolic all-j capacity.
* Interface from the frozen all-h maximal-g algebra (independently audited prior j4–7): Q=q^j, α_i=q−1−c_i, raw=Σα_i[i], K in {0,1}, a=K[j]−raw, E1=α1+a, Ei=αi for i≥2. E1=[j]−Σ_{i≥2}Ei[i] if K=1, all zero if K=0. Required hyperplane normal load = (q−b)(q−1)+K−extra load, hence nonnegative because q−b≥1 and extra≤q for K=1. Integer mass identity ΣEi(q^i−1)=K(Q−1), y0=jQ−(q−b)+K−ΣEi nonnegative, y1=q a. All prior MRD, trace, dual Fourier and final flag packet arguments unchanged. The new geometric lemma is exactly the only former j-specific input.
* For j≤7 previous root verified proofs. For any j≥8 top layer g=0 source, 1≤g<j existing all-h dual saturation, g=j h=j+2 existing boundary, g=j h≥j+3 above. Every lower layer i≥1 generator is q^i times the top generator for j−i at same h (check term ((j−i)q+1)q^(h+j)+q^i u+f q^(j+1)), so coordinate replication gives desired new divisibility and preserves faithful code. Source three basic generators and direct sum closure imply all positive lengths of necessary semigroup are attained. Conversely known necessary conditions exclude all other lengths. Strict minimal generators by source Cor5.18; at j=q,h=j+2 previously audited unique redundant Δ+gpg remove only that. No extrapolation.

Independent root Python finite field controls used different GF8/GF9 defining polynomial and different 2,2,3 block order from author. Exact 186 integer capacity boundaries and every split bad monic polynomial checked in q8 and q9 via synthetic division and unique graph-line index reconstruction. Different line choices correctly yield different omitted counts.

```
186 exact arithmetic boundary checks
8 split 9867 removed 9570 capacity 4175164 E1 2396745 line-point controls 10755 max r+2 8
9 split 12870 removed 12403 capacity 9541132 E1 5380840 line-point controls 11980 max r+2 9
11 split 0 removed 0 capacity 38974342 E1 21435888 line-point controls 14400 max r+2 10
```

Reproduction: Python 3, no dependency, independent script below. Root exact controls supplement proof, not large-case codeword enumeration. Source boundary original statement known, no priority claim.

```python
from itertools import combinations_with_replacement,product
from math import comb
from collections import Counter
from random import Random
# independent field implementation, q8 x^3+x^2+1, q9 x^2+x+2, prime 11
def field(p,d,mod):
 q=p**d
 def digs(x):return [(x//p**i)%p for i in range(d)]
 def enc(v):return sum((a%p)*p**i for i,a in enumerate(v))
 def plus(a,b):return enc([u+v for u,v in zip(digs(a),digs(b))])
 def neg(a):return enc([-u for u in digs(a)])
 def times(a,b):
  v=[0]*(2*d-1)
  for i,u in enumerate(digs(a)):
   for j,w in enumerate(digs(b)):v[i+j]+=u*w
  for i in range(2*d-2,d-1,-1):
   c=v[i]%p
   for j,z in enumerate(mod):v[i-d+j]-=c*z
  return enc(v[:d])
 return q,plus,neg,times
def run(p,d,mod,j=8):
 q,add,neg,mul=field(p,d,mod)
 A=[[add(i,k) for k in range(q)] for i in range(q)]
 M=[[mul(i,k) for k in range(q)] for i in range(q)]
 N=[neg(i) for i in range(q)]
 assert all(any(M[i][k]==1 for k in range(q)) for i in range(1,q))
 def evalpoly(c,r):
  x=0
  for y in c[::-1]:x=A[M[x][r]][y]
  return x
 def extend(c,r):
  a=[0]*(len(c)+1)
  for k,v in enumerate(c):
   a[k]=A[a[k]][M[v][N[r]]];a[k+1]=A[a[k+1]][v]
  return tuple(a)
 def poly(roots):
  c=(1,)
  for r in roots:c=extend(c,r)
  return c
 def root_count(c):
  c=list(c);n=0
  for r in range(q):
   while len(c)>1 and evalpoly(c,r)==0:
    a=[0]*(len(c)-1);a[-1]=c[-1]
    for i in range(len(c)-2,0,-1):a[i-1]=A[c[i]][M[r][a[i]]]
    assert A[c[0]][M[r][a[0]]]==0
    c=a;n+=1
  return n
 polys=set(); omitted=set()
 ds=([j-1,j] if q==j else [j] if q==j+1 else [])
 # use block direct exhaustive inverse maps (different split order 2,2,3)
 fs=[]
 for u in (2,3):
  cc=next(x+(1,) for x in product(range(q),repeat=u) if all(evalpoly(x+(1,),r)!=0 for r in range(q)))
  fs.append(cc)
 def T(v):
  out=[];at=0
  for m,f in [(2,fs[0]),(2,fs[0]),(3,fs[1])]:
   x=v[at:at+m];at+=m
   out+= [M[N[f[0]]][x[-1]]]+[A[x[k-1]][M[N[f[k]]][x[-1]]] for k in range(1,m)]
  return tuple(out)
 def mix(v,u,w):
  return tuple(A[M[u][x]][M[w][y]] for x,y in zip(v,T(v)))
 tables={}
 for m,f in [(2,fs[0]),(3,fs[1])]:
  for u,w in [(1,0)]+[(t,1) for t in range(q)]:
   di={}
   for x in product(range(q),repeat=m):
    tx=(M[N[f[0]]][x[-1]],)+tuple(A[x[k-1]][M[N[f[k]]][x[-1]]] for k in range(1,m))
    y=tuple(A[M[u][a]][M[w][b]] for a,b in zip(x,tx));di[y]=x
   assert len(di)==q**m;tables[m,u,w]=di
 for degree in ds:
  for roots in combinations_with_replacement(range(q),degree):
   c=poly(roots);assert c not in polys;polys.add(c)
   assert root_count(c)==degree
   v=c+(0,)*(j+1-len(c));u,w=v[-2:]
   assert (u,w)==(1,0) or w==1
   x= tables[2,u,w][v[:2]]+tables[2,u,w][v[2:4]]+tables[3,u,w][v[4:7]]
   assert mix(x,u,w)==v[:7];omitted.add(x)
 expected=sum(comb(q+n-1,n) for n in ds);assert len(polys)==expected
 e1=(q**j-1)//(q-1);assert 2*(q**(j-1)-len(omitted))>=e1
 rng=Random(q);checks=0;mx=0
 for _ in range(1200):
  x=tuple(rng.randrange(q) for _ in range(j-1))
  if x in omitted:continue
  for u,w in [(1,0)]+[(t,1) for t in range(q)]:
   v=mix(x,u,w)+(u,w);r=root_count(v)
   assert r<=q-2 or not ds and r<=j
   assert r+2<=q;mx=max(mx,r+2);checks+=1
 print(q,'split',len(polys),'removed',len(omitted),'capacity',2*(q**(j-1)-len(omitted)),'E1',e1,'line-point controls',checks,'max r+2',mx)
for j in range(8,101):
 for q in (j,j+1):
  B=comb(q+j-1,j)+(comb(q+j-2,j-1) if q==j else 0)
  assert 2*(q**(j-1)-B)>=(q**j-1)//(q-1)
print('186 exact arithmetic boundary checks')
run(2,3,[1,0,1]);run(3,2,[2,1]);run(11,1,[])
```

## Additional complete construction and independent finite controls
# Generic polynomial-root + line deletion completes all Kurz generator families (j≤q,h≥j+2)

Primary source Sascha Kurz, Divisible additive codes, arXiv:2611.41770v2, Lemma5.20 source T_j, Cor5.21(a) g0, Theorem5.17 Eq4 necessary semigroup, Cor5.18 minimal generators when 1≤j≤q, h≥j+2 (strict h≥j+3 if j=q). This packet closes remaining maximal g=j for EVERY j≥8,q≥j,h≥j+3 by a uniform bounded-load lemma. Combine frozen all-h nonmaximal [all-h nonmaximal algebra](./kurz-j4-all-h-saturated-completion.md) (g1..j−1 all j,h), all-j maximal boundary [all-j boundary proof](./kurz-j4-h6-all-q-complete-cone-overlay.md) (h=j+2,g=j), source g0, and frozen j≤7 all h (latest [j7 all-h proof](./kurz-j7-all-h-hyperplane-completion.md)). Thus all-layer induction completes EXACT possible lengths for ENTIRE published Cor5.18 necessary-semigroup regime 1≤j≤q,h≥j+2, Δ=q^{h+j}. At j=q,h=j+2 source Eq4 still valid and generation carries, with exactly one redundant G element Δ+gpg by analytical boundary correction [j5 and boundary redundancy](./kurz-j5-all-h-hyperplane-completion.md). No assertion beyond j≤q,h≥j+2 (including arbitrary Δ, j>q, or smaller h). No out-of-scope claim.

## Prior art and novelty boundary
Guruswami–Kopparty, Explicit Subspace Designs, Combinatorica (2016), preprint https://www.math.utoronto.ca/swastik/subspace-designs.pdf (multiplicity-code construction), already uses polynomial subspaces divisible by (X−α)^t and polynomial root multiplicity arguments for subspace designs. Credit this basic construction; do not claim polynomial multiplicity bound itself new. The transferable result here is mixed-dimension point incidence with independently prescribed multiplicities E_i≤q−1, plus rare fully-split polynomial exclusion allowing a large two-copy line family, completing the separate Kurz dual hyperplane interface. Searches for "Divisible additive codes" 2611.41770 combined with polynomial multiplicity, subspace design, aiXiv and isitsolved returned original paper/mirrors and separate subspace-design literature, no visible same-result completed length classification. Firstness remains not formally certified.

## Typed bridge: extra annihilator capacity from frozen all-j geometry algebra
Maximal g=j, h≥j+3, q≥j. Let Q=q^j, t=h−j−2, c=h−2. Nilpotent D field split, ordinary outer MRD, Fourier dual λ into c-space partition, and quotient unit geometry all established in [all-h j4 algebra](./kurz-j4-all-h-saturated-completion.md) (generic algebra). The quotient X dimj+1 has exterior λ uniform L=(q−b)(Q−1)+Σα_i(Q−q^i), where b=c0, α_i=q−1−c_i, b∈1..q−1, i=1..j−1. Fixed lower units d=j−i count F_i=α_i q^{j+1+i}; fixed hyperplanes F0=(q(q−b)−j)Q. For each i≥1 use α_i full scalar orbits of d-spaces weighted q^i, uniform α_i(Q−q^i), leaves residual fixed α_i q^i units. Define raw=Σα_i[i]_q<[j]_q, K=0 iff raw0 else1, a=K[j]_q−raw≥0; add y1=q a variable d=j−1 units. Extra lower spaces in quotient X: E_i=α_i+1[i=1]a copies each weighted q^i. Their annihilator spaces in X* dimension i+1.

Remaining primal uniform (q−b)(Q−1) after extra lower units has exact hyperplane normal multiplicities (q−b)(q−1)+K−load_extra(z). The identity ΣE_i(q^i−1)=K(Q−1) guarantees integer weights via Fourier. If K0 every E_i0. If K1, E1=[j]_q−Σ_{i≥2}E_i[i]_q≤[j]_q, E_i≤q−1 for i≥2, and constant (q−b)(q−1)+1≥q. It suffices to choose the E_i annihilator spaces with maximum nonzero-point incidence≤q. Prior j4..7 separate geometries did this. New generic lemma now does it for all j≥8.

## Generic mixed multiplicity + line-hole lemma
Identify X* with F_q-polynomials p(X) of degree≤j, dimension j+1. For every i=2..j−1 choose E_i distinct t∈F_q, possible since E_i≤q−1. Extra subspaces U_{i,t}={p:(X−t)^{j−i} divides p} have dimension i+1 because divisibility by fixed monic degree j−i polynomial leaves free factor degree≤i. For each nonzero p, define r(p)=Σ_{t∈F_q} multiplicity_t(p), total F_q-root multiplicity. Each t can contribute at most min(multiplicity,j−2) high extra incidences, since exponent j−i each occurs at most once for that t. Thus high-extra point load≤r(p)≤deg p≤j over every characteristic (divisibility not ordinary derivative, so no characteristic issue).

For E1 dimension2 extra spaces, choose inner U of polynomial degree≤j−2 dim j−1, outer complement spanned by X^{j−1},X^j. Graph line partition outside U: identify U with GF(q^{j−1}), embed F_q² into that field (j−1≥2). For each field scalar t graph multiplication B→U, these q^{j−1} disjoint lines partition exterior exactly. Or use a block diagonal T on U with irreducible companion blocks dimension2 or3 (every integer j−1≥2 is 2a+3b) to avoid large field representation. Every uI+vT for (u,v)≠0 invertible since T no F_q eigenvalue, hence lines L_t=span{(t,1,0),(Tt,0,1)} indexed t∈U are pairwise disjoint, unique for each exterior projective point ((uI+vT)t,u,v). This is exact standard lifted-MRD interface.

If q≥j+2, use up to two repeats of these graph lines, capacity2q^{j−1}≥[j]_q≥E1. Every point line load≤2, high≤j≤q−2. Thus total≤q.

If q=j or q=j+1, define bad projective polynomial points r(p)≥q−1. Remove each graph line meeting any bad point. Because graph lines pairwise disjoint, at most #bad graph lines removed. Every retained line now has high load≤q−2 everywhere, including all actual nonzero vectors on it (root multiplicity invariant under scalar). Points not on selected retained lines receive no line load and high≤j≤q. Select E1 from at most two repeats of retained lines; sufficient if 2(q^{j−1}−#bad)≥[j]_q.

Counting bad: every projective polynomial has unique monic representative. For q=j, r≥j−1 implies degree j−1 or j and fully split over F_q (remaining factor degree≤1), number bad B=binom(q+j−2,j−1)+binom(q+j−1,j) ≤3·4^{j−1}≤4^j. For q=j+1, r≥j implies degree j fully split, B=binom(q+j−1,j)≤4^j. Counts exact multisets of roots, no overcount because monic unique factorization. For j≥8, q≥8, [j]_q≤(8/7)q^{j−1}, so q^{j−1}−ceil([j]_q/2)≥(3/7)q^{j−1}−1. Also q^{j−1}≥8^{j−1}≥128·4^{j−1}, whence threshold≥(384/7)4^{j−1}−1>4^j≥B. Thus line capacity safely sufficient all boundary q=j,j+1. This closes every E count generically, no search, and avoids successive-dimension intersection obstructions altogether.

## Complete all-j maximal proof and semigroup induction
Apply lemma to typed completion: normal multiplicity nonnegative for all b. Hyperplane count m_hyp=(q−b)(q^{j+1}−1)−Σ E_i q^i[j−i]/[j]. Mark F0 fixed; y0=m_hyp−F0=jQ−N0−a, N0=q−b+Σα_i−K>0. For K1, y0=jQ−(q−b)+1−ΣE_i>0 since ΣE_i≤[j]; K0 obvious. Variable d=j count y0, variable d=j−1 count y1=q a; both actual ordinary lifted MRD outside local B0 dimc+1 or B1 dimc. Full quotient covered exactly; residual H0 uniform N0Q with holes y0χ_B0+y1χ_B1 and c_iQ flags. Trace packet in GF(q^c) through P1 codim j−1, qN0 packets plus qN0 complement copies, leaves N0Q added to P1; remove y1 B1. Remaining local B0 has y0χ_B0+Σ C_i χ_P_i, C_i=c_iQ except C1=(c1+N0)Q. Identity (q−1)y0=Σ(C_i/Q)(Q−q^i) (from raw and a) gives uniform dual hyperplane coefficient0 and nonnegative integer flag weights C_i/q^{j−i}. Thus all desired c-spaces partition actual dual λ. Annihilator and restore exterior graph families realizes source T_j with length (jq+1)Δ+ρ+jq^{j+1}. Source type divisibility Lemmas5.3,4.2. All algebra independently proved/frozen for arbitrary j before this geometry, no unproved extension.

For any allowed q,j,h, every top layer i0 generator realized: g0 source, 1≤g<j frozen all-h nonmaximal, g=j boundary h=j+2 frozen spread, g=j h≥j+3 either earlier j≤7 or above generic j≥8. Lower layer i≥1 generator equals q^i times a top-layer generator for j−i at same h (source formula), and q^i coordinate repetitions preserve faithful code while multiplying divisibility by q^i. Basic three lengths known source. Thus all G generators have actual codes, and their nonnegative combinations by direct sums/coordinate aggregation; necessity by N1/N2. Source Cor5.18 strict cases gives exact minimum list. At q=j,h=j+2 Eq4 yields generation and earlier analytic boundary theorem gives only Δ+gpg redundant, remove it. This completes every j≤q,h≥j+2. Examples q8,j8,h10: G148,598,201, exact minimum148,598,200, sole redundant 1,170,935,904,190,070,785 (BigInt arithmetic); q9,j8,h10: minimum382,039,651. No claim other h,j regimes or arbitrary Δ. This is a full theorem in the source's stated necessary-conditions range.

## Independent exact GF8/GF9/GF11 geometry controls
Actual degree2/3 irreducible companion blocks checked every nonzero (u,v), exact inversion table on each block (all failures0), characteristic2 GF8 modulus x³+x+1; GF9 modulus x²+1 over F3; q11 prime. j8,m7 blocks3,2,2. Enumerate every monic fully split bad polynomial via exact multiset factors, check root multiplicity independently by repeated synthetic division, normalize degree and solve each block inverse to identify actual unique graph index; reconstruct polynomial from that line and outer coordinates, mismatch0. Delete unique graph indices. Thus every actual bad point explicitly mapped to its unique omitted graph line, without need enumerate all projective space. Also enumerate all normalized projective points on first1024 retained graph lines as independent positive controls and evaluate high load with every high E_i=q−1 using nonzero roots.

GF8,j8: irreducible lower coefficients [2,1,0,1] cubic, [1,1,1] quadratic (base-field integer coefficient labels). Unique bad degree7/8 monic count9867, distinct9867, independent division/index mismatch0. Omitted8645 graph lines of2,097,152, retained two-copy capacity4,177,014>E1_max2,396,745 (margin1,780,269). Actual9216 normalized points of1024 kept lines, max sample load7, bad retained0.
GF9,j8: cubic [3,1,0,1], quadratic [4,0,1]. Degree8 bad12870, distinct12870, division/index mismatch0. Omitted12302 graph lines of4,782,969, capacity9,541,334>E1_max5,380,840, margin4,160,494. Actual10240 points, max sample load9, bad retained0.
GF11,j8: cubic [4,1,0,1], quadratic [1,0,1]. No bad deletion (q≥j+2), all19,487,171 graph lines, capacity38,974,342>E1_max21,435,888. Actual12288 line points max sample load8≤q. All block inversion checks zero.

This independently verifies the complete rare-bad-point condition in both boundary q cases (all bad monic polynomials enumerated, exact inverse graph index and deletion), and actual graph geometry. No need brute force j8 full code. All other proof interfaces already verified in frozen j4..j7, all-h nonmaximal and boundary notes. This is actual global theorem (for source range) with proof, not just finite evidence. No physical implementation claim.
