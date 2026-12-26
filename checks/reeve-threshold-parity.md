# Reeve negativity thresholds: uniform error and distinct parity constants

For dimension d≥3 write m=d−2. Let Q_d be the smallest positive integer beyond which the coefficient of t^k in the Reeve Ehrhart polynomial is strictly negative for all heights q≥Q_d, with k=1 for odd d and k=2 for even d. Write H_d=Σ_{j=1}^d 1/j, H_d^(2)=Σ 1/j², L=H_{d−1}−1. Define T_d=d(d+1)(d−2)H_d/2 for odd d; T_d=d(d+1)(d−2)(H_d²−H_d^(2))/(4L) for even d. **Theorem:** |Q_d−T_d|<2d+1. Hence Q_d∼(1/2)d³ log d along odd dimensions and Q_d∼(1/4)d³ log d along even dimensions.

## Derivation
Using [Lim–Bayad, Proposition 3.1 and Theorem 4.2](https://arxiv.org/html/2612.01096v1), E_(d,q)(t)=binom(t+d,d)+Σ_{r=1}^{q−1}binom(t+1+floor(mr/q),d). Set C_j=[t^k]binom(t+j,d), j=1,…,m, B=[t^k]binom(t+d,d). The multiplicity of floor(mr/q)=s is N_s=ceil((s+1)q/m)−ceil(sq/m)−1_{s=0}. For q=mℓ+a define δ_s=ceil((s+1)a/m)−ceil(sa/m)−a/m−1_{s=0}; N_s=q/m+δ_s and |δ_s|≤1. The selected coefficient is B−σ_d q+R_a, R_a=Σ δ_s C_(s+1), with known σ=2/[d(d+1)m] in odd d and 2L/[d(d+1)m] in even d. Product expansion gives B=H_d or (H_d²−H_d^(2))/2 respectively, so T_d=B/σ.

For j=1,…,d−2, expansion around the unique zero factor gives C_j=(−1)^(d−1−j)/[d binom(d−1,j)] in odd d, multiplied by H_j−H_(d−1−j) in even d. This harmonic difference is at most L in magnitude. The sum of reciprocal binomials is ≤4/(d−1), by bounding the endpoints and the remaining terms by the second inverse binomial (d=3,4 immediate). Therefore |R_a/σ|≤2(d+1)(d−2)/(d−1)<2d. The real crossing is T_d+R_a/σ in residue class a, with strict negativity above that crossing. Every positive q≤T_d−2d is nonnegative, every q>T_d+2d negative. The eventual integer threshold differs from T_d by <2d+1. The two asymptotic constants follow from H_d∼log d and bounded H_d^(2).

## Exact replay
For each residue a modulo m, compute its last positive nonnegative height q=a+m floor((T_d+R_a/σ−a)/m). Take 1+max(0, all positive candidates). Expand integer-scaled products ∏_{j=0}^{d−1}(t+i−j)/d! to check the coefficient signs without floats. Independent selected-dimension replay checked 859 residues, e.g. Q_11=1800, Q_12=1561, Q_127=5512250, Q_130=3442176, Q_257=51808350. Earlier d=3..120,128,256,512 tests cover 7,911 residues. In d=6 the coefficient is negative at q149, zero at150 and positive at151, so the first negative is not the eventual threshold.

## Scope
[Lim–Bayad](https://arxiv.org/html/2612.01096v1), Remark 4.6 and §5 motivate the uniform correction and growth. This is the selected eventual coefficient threshold, not a general sign-pattern theorem. Historical priority and external peer review are unconfirmed.
