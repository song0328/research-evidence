# Generic torus random-walk discrepancy exponent; a Prescott–Su counterexample

## Scope and prior work
Primary source: https://arxiv.org/pdf/math/0309011. This independently checked mathematical argument is scoped as follows: Haar-almost every fixed generator matrix, exact power exponent only up to logs; no explicit named irrational matrix or universal badly approximable claim. Historical priority has not been established; no peer-review claim.

## Theorem (more general than original)
Let μ be a finitely supported probability on Z^m, all support weights positive, whose difference lattice L=span_Z{s−s0: s∈supp μ} has rank r≥1. Let A be chosen once, uniformly from T^(m×d) with independent Haar entries. The homomorphism π_A:Z^m→T^d sends integer column vector x to A^T x modulo 1. Let P_A=π_A* μ (pushforward), and let D(P) be the supremum of |P(B)−U(B)| over axis-parallel products of half-open circular arcs B, including wrap and full circles. Then:
(1) For all A and integer k≥1, D(P_A^{*k}) ≥ c_μ k^(−r/2).
(2) E_A D(P_A^{*k}) ≤ C_{μ,d} k^(−r/2)(1+log k)^d.
(3) For almost every fixed A, for every ε>0,
  D(P_A^{*k}) = O_{A,μ,d,ε}(k^(−r/2)(1+log k)^(d+1+ε)).
In particular log D / log k → −r/2. For the original law μ uniform on ±e_i in Z^n, difference lattice has rank n (contains 2e_i for every i). For every d≥2 and n≥1 almost every fixed A has D=o(k^(−n/(2d))), contradicting the conjectured universal lower. d=1 no contradiction; prior sharp exponent credited. No claim exact log factors, explicit named irrational matrix, or that badly approximable A must have this improved rate. A is not resampled between steps, and the a.e. set has full measure; it supplies actual existence of fixed counterexamples. Original uniform-labeled generators coincide with their set measure almost surely since duplicate and antipodal coincidences have zero Haar measure.

## Proof
Choose a Z-basis b_1,...,b_r of difference lattice, write s=s0+Σ_j v_j(s)b_j with integral coordinates, and v(s0)=0. The vectors v(s) span R^r. Translation by kπ_A(s0) does not change D, so work on step law ν of v(s) in Z^r. The image generator rows B_j=A^T b_j jointly have independent Haar entries: integer matrix of b_j has full real rank, its map T^m→T^r is surjective (solve the real linear equation for any lifted target, then reduce mod1), and a surjective continuous group homomorphism pushes Haar to Haar; columns independent. Equivalently for each nonzero integer h∈Z^d, A h is Haar in T^m because multiplication by a nonzero integer on the circle is onto, and its r-dimensional image under the basis is Haar. No independence between different h needed.

For fixed h≠0, let z be these r phase coordinates; z uniform in T^r. The corresponding Fourier coefficient is, up to a unit phase, φ(z)=Σ_s p_s exp(2πi v(s)·z), so
   1−|φ(z)|²=2Σ_{unordered distinct s,t}p_s p_t[1−cos(2π(v(s)−v(t))·z)].
Choose r linearly independent v(s_j) from the support differences to s0. With p_min>0 and 1−cos(2πx)=2sin²(π||x||)≥8||x||² (using sin u≥2u/π on [0,π/2]), obtain
   1−|φ(z)|²≥16 p_{s0} min_j p_{s_j} Σ_j ||v(s_j)·z||² = c Σ_j ||...||².
The full-rank integer linear map z→(v(s_j)·z)_j again pushes Haar to Haar, hence its coordinates independent uniform. Consequently
   E_A |P̂_A(h)|^k = E |φ(z)|^k
      ≤ E exp(−(ck/2) Σ ||u_j||²)
      = (2∫_0^{1/2} exp(−ck x²/2)dx)^r
      ≤ (2π/(ck))^(r/2).
Here |φ|^k=(|φ|²)^(k/2)≤exp(−(k/2)(1−|φ|²)). Valid k≥1, all nonzero h. For uniform ±generators one may also derive directly |mean cos|≤mean |cos|≤1−(2/n)Σ ||2phase||², giving same order; this is not required.

ETK from Prescott–Su Eq(2):
   D(P_A^{*k}) ≤ (3/2)^d [2/(M+1)+Σ_{h≠0, ||h||∞≤M} |P̂_A(h)|^k / R(h)],
where R(h)=Π_{i=1}^d max(1,|h_i|). (The source notation has a typographical upper-index n in R, but h in Z^d; product over d as in surrounding equation.) Exact harmonic weight sum is (1+2Σ_{i=1}^M 1/i)^d−1. Hence after expectation with M=ceil(k^(r/2)), (2) follows.

Measurability: the supremum can be taken over boxes with rational arc endpoints, approximating each half-open lifted interval [a,b) by rational lower approximants a_j↑a,b_j↑b, avoiding indicator ambiguity (at a included, at b excluded). Whole circles handled separately. Countable sup of measurable finite-support probabilities. For convolution, D(P*Q)≤D(P), since translated circular boxes remain boxes, U translation-invariant, and P*Q(B)−U(B)=∫[P(B−y)−U(B−y)]dQ(y). Thus D_k nonincreasing in k.

On dyadic k_j=2^j, Markov with threshold 2^(−jr/2)(1+j)^(d+1+ε) bounds event probability by C(1+j)^(−1−ε); sum finite. First Borel–Cantelli (no independence required) yields almost surely only finitely many exceedances, hence bound for all dyadic times with A-specific constant. For 2^j≤k<2^(j+1), monotonicity D_k≤D_{2^j} and 2^(−jr/2)≤2^(r/2) k^(−r/2), proving (3). Intersect the measure-one sets for ε=1/q, q positive integer, to obtain all ε>0 simultaneously.

For lower (1), let S_k be sum of k iid ν steps in Z^r, mean km0, variance trace k V where V=E||v−m0||²>0. Markov on squared Euclidean displacement gives probability≥1/2 within radius √(2kV). This ball contains at most (2√(2kV)+2)^r lattice points (bound lengths of intervals with arbitrary centers), so one lattice atom has mass ≥1/[2(2√(2V)+2)^r k^(r/2)]. Projection and translation cannot decrease its mass at the projected point (possibly increase by collisions). Shrinking circular boxes about the atom yields D≥atom mass, since box U→0. This proves the lower independently of their Dirichlet proof. r=0 would give deterministic step and D=1, omitted. Combine both inequalities and log factors slower than any power, so exact exponent and strict contradiction d≥2.

## Exact controls (exact integer arithmetic)
- 24 even moments E φ^(2l) for uniform ±unit steps n=1..4,l=1..6, via closed formula (2l)!Σ_{j1+...+jn=l}∏(j_i!)^-2 and separate actual walk DP on Z^n and grid modulus 2l+1; equality from absence of wrap coincidences for length 2l.
- 584 finite-field phase uniformity checks p=3,5,7, dimensions1..3, every nonzero h.
- 115 actual rational walks in d2, p=3/5 n1 and p3 n2, 920 step probabilities; exact continuum wrapped-box discrepancy monotonic, max atom lower and mass preserved. For a circular interval capturing a among p grid sites, extreme lengths in closure are max(0,a−1)/p and min(p,a+1)/p (consecutive block). For product box and fixed included points, volume extrema obtained independently, hence rational exact supremum. Not evidence of asymptotic Haar-generic convergence from rational generators, which never converge to Haar.
- 18 generalized weighted source moment controls: convolution of differences return mass equals squared mass sum of source walks on 3 actual nonuniform finite support sets, including rank1 subset embedded in Z² and affine rank2 in Z³. Controls support proof identities but do not replace analytic theorem.
Replay function body 1:
