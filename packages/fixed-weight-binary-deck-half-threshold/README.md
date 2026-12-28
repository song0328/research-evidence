# An asymptotic half-weight upper bound for binary subsequence reconstruction

Research proof candidate, independently reviewed for the stated mathematical scope with exact finite controls. It has not been externally peer reviewed or formally certified. Historical priority and sharpness are not established. The bound is uniform in word length for a fixed number of ones; it does not address unrestricted weight.

## 1. Statement

Let W_s be the class of finite binary words with exactly s ones. For every fixed epsilon in (0,1), there is K(epsilon) such that for k>=K(epsilon), if two binary words of length at least k have the same k-deck and one has s<=(2-epsilon)k ones, the words are identical. Consequently

    r(W_s) <= (1/2 + o(1)) s.

Here r(W_s) is the *ambient* reconstruction threshold of Angal et al., arXiv:2610.41110, not merely the within-class one. Equality of decks already fixes total length and weight. The proof applies to the rational total-degree-three support obtained from the known plane Cayley–Bacharach theorem. It does not assert sharpness or a bound for words with unrestricted weight.

The mechanism used here is a two-prime matching test on the actual bounded one-indices, together with a degree-four polynomial change of observation whose pair differences have a uniform p-adic valuation even when two cubic roots nearly coincide.

## 2. Deck reduction and the geometry input

Assume equal k-decks and lengths >=k; total deck cardinalities binom(N,k) fix the common length N. For l<=k, summing the l-decks of all k-subsequences gives the word's l-deck multiplied by binom(N-l,k-l), so all l-decks agree. In particular both words have weight s.

Let x_i,y_i be their counts of preceding zeros at their i-th 1, i=1,...,s. Together with N,s these determine the words, including trailing zeros. If the words differ, let T={t_1,...,t_n} subset [s] be the nonempty set of actual one-indices with x_t != y_t. For r,j>=0 with r+j<=k-1, sum all counts of patterns formed by r zeros and j ones in some order followed by a final one. Counting by that final one gives equality of

    sum_i binom(x_i,r) binom(i-1,j)
    and sum_i binom(y_i,r) binom(i-1,j).

The products of binomial polynomials form a rational basis through each total degree. Hence for every P(t,z) of total degree <=k-1,

    sum_{t in T} [P(t,y_t)-P(t,x_t)] = 0.                 (M)

With P=t^j z and j=0,...,k-2, distinct t and nonzero d_t=y_t-x_t imply n>=k by Vandermonde.

The 2n rational affine points (t,x_t),(t,y_t), viewed in complex projective plane with homogenizing coordinate 1, are all distinct. Their signed relation (M) with every sign +1 or -1 implies the degree-(k-1) Cayley–Bacharach condition: if a homogeneous degree-(k-1) form vanishes at all but one point, its dehomogenization in (M) forces the last value zero. The known theorem of López–Pirola, Lemma 2.5, as recalled in Nicola Picoco, *Geometry of Points Satisfying Cayley-Bacharach Conditions and Applications*, arXiv:2201.01665v2, Theorem A and its paragraph immediately following, says in P^2: a CB(d) set with at most h(d-h+3)-1 distinct points lies on a curve of degree h-1 for h>=2. We use only h=4, d=k-1, giving the threshold 4k-9; if n<=2k-5 then 2n<=4k-10. Primary source: https://arxiv.org/pdf/2201.01665, pp.1–2, theorem A and attribution to [LP, Lemma 2.5]. Thus these points lie on a nonzero affine polynomial F(t,z) of total degree <=3, chosen rational: the coefficient nullspace of the rational evaluation matrix is nonzero over C, so nonzero over Q.

All subsequent reasoning is elementary and proves no signed configuration (M) under the finite numerical gates below can be supported on this cubic. 

## 3. A prime-matching lemma with no coefficient-height restriction

Take distinct primes p,q satisfying s/2<p<q. On T subset [s], at most two points have the same residue modulo p. Every double class gives a pair t,t+p with the lower element <=floor(s/2) and upper >floor(s/2). Call U_p the singleton count and M_p=(n-U_p)/2 the double-class count. Fix
    D = sum_{t>s/2 in T} t - sum_{t<=s/2 in T} t.
Then D=M_p p+E_p, where E_p is the signed sum of singleton elements, so |E_p|<=s U_p. Likewise for q. Subtract:
    n(q-p) = q U_q - p U_p + 2(E_p-E_q).
If q<=s, this implies n(q-p)<=3s(U_p+U_q). When both singleton counts are <=B, n(q-p)<=6sB. Thus n(q-p)>6sB guarantees one prime has >B singleton classes. We will use B=11. In our application q<k<=n<=s. Importantly the matching and the fixed lower/upper split refer to actual one-indices, not a compressed renumbering.

For such a prime, define W(t)=prod_{u in T}(t-u). At a singleton W'(t) is a p-adic unit; at a double class W'(t) is divisible by p. The number of double classes is at least n-p because there are at most p nonempty residue classes.

## 4. Equal-moment interpolation and the primitive contradiction

For any rational polynomial f(t,z) of total degree D_f<=k-1, write g_t=f(t,y_t)-f(t,x_t). Then (M) implies sum g_t t^j=0 for 0<=j<=k-1-D_f. Define
    P_f(X)=sum_{t in T} g_t W(X)/(X-t).
This is a rational polynomial with P_f(t)=g_t W'(t). The expansion
    P_f(X)/W(X)=sum_{j>=0}(sum_t g_t t^j) X^{-j-1}
at infinity yields deg P_f<=n-k+D_f-1 if nonzero (the zero polynomial is allowed).

Suppose at all active t outside a set of <=B bad residue classes, a single common rational scaling of f makes g_t a p-adic unit. We choose p as in section 3, with >B singleton classes. Assume at least one good residue is available and the following gates:
    ceil(n/2)-B > n-k+D_f-1,
    n-p-B > n-k+D_f-1.
There are at least ceil(n/2)-B distinct good residue classes. At representatives P_f(t)=g_t W'(t) lies in Z_p. Choose deg-bound+1 such representatives: their Vandermonde determinant is a p-unit, so every rational coefficient of P_f lies in Z_p, even if many bad-node values were initially not controlled. At one good singleton the value P_f(t) is a unit, so reduction of P_f is nonzero. At each good double class P_f vanishes modulo p. There are >=n-p-B such distinct roots, more than its degree bound. Contradiction.

We will provide f of degree <=4 and B<=11 for every rational total-degree-3 F with two distinct rational roots over each active t. The above gates hold, uniformly, if
    k-n/2>14,  p<k-14.
The ceil improves this bound slightly; these sufficient inequalities are deliberately simple.

## 5. Vertical degree at most two

If the z-degree of F is zero, all t are zeros of a degree<=3 univariate polynomial, impossible for n>=k>3. If z-degree one, F=A(t)z+B(t), A nonzero polynomial of degree<=2. Two distinct roots force A(t)=B(t)=0 at every active t, again impossible.

If z-degree two, F=A(t)z^2+B(t)z+C(t), with deg A<=1, deg B<=2, deg C<=3, A nonzero. Write N=B^2-4AC, deg N<=4. At each t with A(t)!=0,
    (y_t-x_t)^2=N(t)/A(t)^2.
Since n>3 there is such a t and N is not identically zero. For a nonzero rational polynomial J define its Gauss valuation v_G(J)=min over nonzero coefficients of their p-valuations, and its primitive form J*=p^{-v_G(J)}J, so J* lies in Z_p[t], and its reduction is nonzero. Mark bad the residues where A* or N* reduce to zero. There are at most 1+4=5. For any good residue, actual A(t),N(t) are nonzero and have valuations v_G(A),v_G(N), even when coefficients have p-dependent denominators. Thus the displayed identity gives
    v_p(y_t-x_t) = v_G(N)/2 - v_G(A).
This is a fixed integer (there is a good active singleton whose pair differences are rational and nonzero). Choose f(t,z)=p^{-v} z, where v is this integer. All good differences are p-units. No division at any pole is used: if A(t)=0 or its primitive reduction vanishes, that class is excluded before applying section 4.

This covers quadratic-in-z cubics and conics.

## 6. Vertical degree three, including singular and reducible cases

Since F has total degree <=3, its leading coefficient in z is a nonzero rational *constant*. Divide to make it monic and depress the cubic by an affine shift: write z'=z+L(t)/3 where L is its original z^2 coefficient (degree<=1). Then
    (z')^3 + a(t) z' + b(t)=0,     deg a<=2, deg b<=3.
Let Delta(t)=-4a(t)^3-27b(t)^2, degree<=6. If Delta is identically zero, F has a repeated irreducible factor over Q(t)[z]. Monicity and Gauss's lemma imply a repeated nonconstant factor in Q[t,z]. The product of its distinct irreducible factors is then a rational polynomial of total degree <=2 with exactly the same affine zeros (total degrees add under multiplication, and the discarded factor had positive degree). Return to section 5. This argument does not require F irreducible or geometrically nonsingular.

Now Delta is not identically zero. Exclude the zeros, modulo p, of the primitive form of each *nonzero* polynomial among a,b,Delta. Identically zero a or b has valuation +infinity at every t, is not reduced, and contributes no bad residues. At most 2+3+6=11 residue classes are bad. At every good t, all three roots of the depressed cubic are rational: two are the supplied rational coordinates shifted by L(t)/3, and the third is minus their sum. Delta(t) !=0, so all three are distinct. Every nonzero coefficient polynomial has its fixed Gauss valuation at these t. We use p>3.

Let h be the least of the three pair-difference valuations, H the greatest. The p-adic ultrametric gives the pattern h,h,H. Also h equals the smallest root valuation: each difference is a difference of roots, and each root is the sum of its two differences from the other roots divided by 3. Thus all scaled roots p^{-h}z' are integral and at least one a unit. The elementary symmetric functions imply
    v_p(a(t))>=2h, v_p(b(t))>=3h.
If both inequalities were strict, reduction of the scaled cubic would be Z^3, all three scaled roots reducing to zero, contradiction. Hence
    h=min(v_G(a)/2, v_G(b)/3),
with v_G(0)=+infinity. The discriminant is the product of squared pair differences, so
    H=v_G(Delta)/2 - 2h.
Existence of a good active singleton makes h,H integers, and both are independent of the active index. This holds even if a,b have rational coefficients with arbitrary denominators or Delta has arbitrarily high valuation; no prime avoidance based on coefficient magnitudes.

If H=h, choose f=p^{-h} z' (total degree 1). Every paired difference is a unit.

If H>h, the unique close pair has roots m+e,m-e, and the third is -2m. Because p>3, v_p(e)=H and v_p(m)=h (far differences are 3m+e and 3m-e). At this t the coefficients are
    a=-3m^2-e^2,
    b=2m(m^2-e^2),
    v_p(a)=2h.
Then the rational expression R=-3b/(2a) obeys
    R-m = -4m e^2/(3m^2+e^2),
    v_p(R-m)=2H-h>H.
Use the *polynomial* (no poles and degree<=4)
    f_0(t,z)=2a(t)(z')^2 - 3b(t)z'.
For a pair of distinct roots u,v, its difference equals
    f_0(u)-f_0(v) = 2a (u-v)(u+v+R).
For the close pair, u+v+R=2m+R=3m+(R-m), which has valuation h, whereas u-v has valuation H. For either far pair, u+v+R=-m±e+R=±e+(R-m), whose valuation is H, whereas u-v has valuation h. In all three cases the valuation of the displayed difference is exactly 3h+H. There is no cancellation because the competing valuations are strictly distinct and p>3. The same f_0 works at every good t and regardless of which pair was selected. Consequently f=p^{-(3h+H)} f_0 has unit pair differences at every good t. Total degree is <=4 because z' is affine, a deg<=2, b deg<=3. Importantly R is only used inside the proof at good t where a(t) is a nonzero unit times p^{2h}; f itself has rational polynomial coefficients at all t.

This completes the last geometric family.

## 7. Finite sufficient criterion, asymptotics, exact scope

For integers k,s with k<=s<=2k-5 and k-s/2>14, suppose there are primes
    max(3,s/2)<p<q<k-14,     q-p>66s/k.
For any hypothetical collision n∈[k,s], section 3 ensures one of the two primes has >11 singletons, since n(q-p)>66s. Both satisfy the section 4 degree and residue gates. Sections 5–6 give a contradiction for the degree<=3 support furnished by section 2. This finite criterion is purely sufficient; no assertion of necessity. In particular these are finite arithmetic checks, not numerical word search.

For 0<epsilon<1 and s<=(2-epsilon)k, either s<k and the elementary Vandermonde bound suffices, or the first two finite gates hold for all sufficiently large k. By the prime number theorem choose p in ((1-epsilon/3)k,(1-epsilon/4)k) and q in ((1-epsilon/8)k,(1-epsilon/9)k) for all sufficiently large k. They exceed s/2, are separated by a positive constant times k, and are <k-14. Thus eventual reconstruction for each fixed epsilon follows. Taking any fixed eta>0 (eta<1/2 suffices) and k=ceil((1/2+eta)s) gives s<= (2-epsilon)k with epsilon fixed positive, establishing the stated limsup <=1/2. No appeal to uniform effective bounds on prime gaps or degree-3 coefficients.

The primary-source 2026 prior theorem is Angal–Ascoli–He–He–Post–Soe–Zhukova, https://arxiv.org/html/2610.41110v1, Theorem 1.1 (r(W_s)<=s for s>=5), definitions in §1. The geometric reduction uses a classical theorem, while the proof uses a polynomial re-embedding and prime-residue matching argument to handle the resulting cubic. Priority beyond the checked material is not established.

## 8. Controls and explicit failure if a hypothesis is removed

See standalone check.py and its replay output. The local cluster arithmetic and matching identity are mathematically separate; the code checks them using rational exact arithmetic without relying on the proof's symbolic transformations alone. Numerical controls do not establish the complete theorem.

Explicit essential restriction p>3: at p=3 roots (m+e,m-e,-2m) with m=1,e=9 are (10,-8,-2), valuations of pair differences are (2,1,1), but a=-84, b=-160 so a does not have valuation 2h. The same degree-four f_0 has differences of valuations that need not give the proof's uniform predicted value 3h+H=5. The precise outputs are checked in code; this is a local rational-root counterexample, not deck collision. Likewise dropping the assumption p>s/2 breaks the two-element residue pairing (T={1,6,11},s=11,p=5, one residue with three active points). The one-prime singleton guarantee fails e.g. T={1,2,6,7},s=7,p=5 (all paired); the separated two-prime matching inequality is not replaceable by mere residue pigeonholing.
