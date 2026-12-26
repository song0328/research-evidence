# Infinitely many periodic resonances in Farey-tree interval exchange

## Scope and prior work
Primary source: https://arxiv.org/html/2606.30629v2#S2.SS2. This independently checked mathematical argument is scoped as follows: A countable sequence of resonant parameters; uniqueness of the resonance equation and exact open periodic islands, not classification of all s, generic parameters or positive parameter-measure exceptional set. Historical priority has not been established; no peer-review claim.

## Theorem
For each positive integer k, the resonance equation H_k(s)=0 has a unique real root s_k>1; at that root the specified interval exchange admits an open interval of points of exact period k+1. Uniqueness is of the equation, not of every parameter exhibiting that period. Thus it is neither minimal nor uniquely ergodic. The s_k are strictly increasing and unbounded. Moreover, the union of those k+1 periodic translates has normalized Lebesgue measure tending to one. The source's universal question has negative answer to both properties. This does NOT classify all s nor decide generic s or s=5/4 as pictured.

## Proof
The length vector is over reduced fractions p/q∈(0,1] with length q^{-2s}. Define a=2^{-2s}, δ=Σ_{q≥2} φ(q)q^{-2s}, L=1+δ, and t=(δ−a)/2. Because p/q↔(q−p)/q pairs all fractions strictly between0 and1 except 1/2 and keeps denominator, each half of the alphabet below/above1/2 has total t. Thus the top interval J labelled1/2 is (t,t+a); its bottom interval is (1,1+a), as bottom order begins 1,1/2. The top interval I labelled1 is (δ,1+δ); its bottom interval is (0,1). On these interiors T is translation by 1−t and −δ respectively. No use of any other interval boundary or finite truncation. Since δ>a>0, t>0 and t+a<δ.

Set resonance equation H_k(s)=(2k+1)δ(s)−(2+a(s))=0, equivalently 1−t=kδ. Existence/uniqueness: for s>1, δ is continuous and finite by absolute local uniform convergence (φ(q)≤q). Identity Σ_{d|q}φ(d)=q and absolute multiplication of Dirichlet series give 1+δ=ζ(2s−1)/ζ(2s); thus δ→∞ as s↓1 (denominator tends ζ(2)>0). As s→∞ δ→0, by dominated convergence on s≥2. Ratio δ/(2+a)=(δ/a)[a/(2+a)] strictly decreases because δ/a=Σ_{q≥2}φ(q)(2/q)^{2s} is positive nonincreasing, and positive a/(2+a) strictly decreases. Its limits are ∞ and0. So exactly one s_k satisfies ratio1/(2k+1); strict ordering, and s_k→∞. At the root δ=(2+a)/(2k+1)<1 since a<1/4 and k≥1.

For any x∈J, first T(x)=x+kδ∈(1,1+a), and all x+jδ for 1≤j≤k lie inside I: lower x+jδ>δ, upper x+jδ≤x+kδ<1+a<1+δ. Each subsequent step subtracts δ, so T^{k+1}x=x. Those k+1 points are distinct since δ>0; all are interior top intervals and images are interior bottom intervals, hence avoid both singular sets. Their periodic orbits have no endpoint, hence violate source Def2.10/2.13 (not just a generic convention). The disjoint open intervals J_j=J+jδ, j=0,..,k, form a cyclically permuted invariant set U under T: J→J_k→...→J_0. Disjoint because width a<δ. U lies in domain and range interiors, giving continuum of distinct periodic-orbit uniform Borel measures with no mass on singularities, and also normalized Lebesgue on U is invariant. Since (k+1)a<(k+1)δ<1+δ (kδ=1−t<1), normalized measure of U is strictly between0 and1, distinct from the global normalized Lebesgue invariant measure. Thus non-unique ergodicity under their exact Def2.15.

As k→∞, δ(s_k)/a(s_k)→1 by dominated convergence on q>2; kδ=k(2+a)/(2k+1)→1. Hence ka→1, normalized U measure (k+1)a/(1+δ)→1. In fact s_k=(log_2 k)/2+o(1). Optional sharper asymptotic: δ−a∼2·3^{-2s} since φ(3)=2 and tail/3^{-2s}→0 by dominated convergence for s≥2. Then 1−|U|/L=[(k+3/2)(δ−a)]/(1+δ)∼2 k^{-log_2(3/2)}. These are explicit positive-measure periodic islands of unbounded periods at a countable resonance parameter set, NOT a claim of positive parameter-measure exceptional set.

## Actual exact controls (no approximate root substitution)
For s=j/4 (integer j≥5), use B=10^18 and Q=10000. Compute φ(q) independently by sieve, floor(B q^{-j/2}) = isqrt(floor(B²/q^j)); lower δ bound sum φ floor/B, upper add sum φ/B and integral tail ∑_{q>Q} q^{1-j/2} ≤ 2/((j−4)100^{j−4}). Round tail upward. Same bounds for a. Verified strict H_k positive/negative at rational endpoints, keeping 169,983 exact terms across17 distinct j. Brackets and exact B-scaled signed lower margin at left / negative upper margin at right:
k1 (1.25,1.5): 628865416865344781 / 1019584041831192901
k2 (1.25,1.5): 2499293491639999223 / 282640069718654835
k3 (1.5,1.75): 453603902181100835 / 754199472256521302
k4 (1.5,1.75):1190347874232843931 /373002650716007834
k5 (1.75,2):8186837156799961 /845608089680159839
k10 (2,2.25):260657177699529485 /610096594218344033
k20 (2.25,2.5):755710621567564021 /236318180381029625
k50 (2.75,3):884440856471074195 /71291681123837656
k100 (3.25,3.5):610413143250463845 /215030225236278490
k500 (4.5,4.75):64928100805367971 /555316803754627130
k1000 (5,5.25):25657012377907829 /577480230722302066
Not exact algebraic values of s, which are defined by unique analytic root; proof not dependent on computational signs.
Independent algebraic itinerary check with rational a,δ satisfying resonance (these are synthetic parameter pairs testing geometry, NOT actual q-series values). For k=1..1000, choose a=1/(2k+2), δ=(2+a)/(2k+1); verify midpoint and all intermediate intervals by exact BigInt scaled arithmetic; perturb δ by ±2 units in common denominator, retain itinerary but return residual nonzero. 1,501,500 intermediate comparisons and 2000 negative perturbations. This separates root condition from merely being close to a periodic point.
