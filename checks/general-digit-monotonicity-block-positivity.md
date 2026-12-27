# General digit-set monotonicity: residue balance and finite block positivity
Let ℓ≥2, D finite nonnegative integers with 0 in D, p(z)=Σ_{d∈D} z^d, and f(n)=[z^n]F(z) for F(z)=∏_{j≥0}p(z^{ℓ^j}). The product is formally well-defined and converges for |z|<1. If f(n) is nondecreasing then U(z)=1+z+...+z^(ℓ−1) divides p(z). The same holds for eventual nondecreasing f if |D|≥2.

## Necessity
H=(1−z)F has nonnegative coefficients when f is nondecreasing. For ζ any nontrivial ℓ-th root of unity and 0<r<1, |H(rζ)|≤H(r). Using F(z)=p(z)F(z^ℓ), divide by the positive F(r^ℓ), then let r approach1: |(1−ζ)p(ζ)|≤0, hence p(ζ)=0. For eventual nondecreasing, finite negative coefficients allow additive bounded correction 2C to the inequality; F(r^ℓ)→∞ if |D|≥2, giving the same conclusion. The polynomial U is squarefree. Taking the remainder mod z^ℓ−1 shows that divisibility is equivalent to all digit-residue class counts equal. Balance alone is insufficient, e.g. binary D={0,3}, f(0)=1 but f(1)=0.

## Sufficient finite certificate and example
If p=Uq and q has integer coefficients, then H(z)=∏_{j≥0} q(z^{ℓ^j}) by telescoping. If for some k≥1 the finite block Q_k(z)=∏_{j=0}^{k−1}q(z^{ℓ^j}) is coefficientwise nonnegative, group factors in blocks to conclude H is nonnegative, so f is nondecreasing.

For binary D={0,1,2,3,5,8,9,10,12,13}, q=1+z²+z⁵−z⁶+z⁷+z⁹+z¹². Exact convolution finds negative indices 6 for Q1,24 for Q2,42 and60 for Q3; Q4 has degree180, all coefficients nonnegative, max8 and sum625. Consequently local quotient positivity is not necessary for global monotonicity. Multiplying p by 1+z^M for any M>13 yields infinitely many distinct 0/1 digit polynomials, still with negative q coefficient at6 and nonnegative fourth block.

Reproduce via integer polynomial multiplication with sparse exponent dilation 1,2,4,8. Independent recurrence f(n)=Σ_{d≤n, d≡n mod2}f((n−d)/2), f(0)=1, and block coefficient recurrence with radix16 for H agree on every difference through n=50,000, f(50000)=1135725208. The proof covers all n, not just this finite check.

## Prior and scope
[Coons, The Calkin–Wilf problems on ℓ-ary partition functions, §3](https://arxiv.org/pdf/2611.08109) asks general product monotonicity and handles consecutive digit sets separately. [Ganz, Growth exponents of bounded ℓ-ary partition functions, Theorem 6.1 and §9.5](https://hexagonmath.org/pdf/2612.07617v2) provides distinct growth-exponent criteria for general digits. This note concerns balance of *each residue* and a signed-quotient block certificate, not a new growth exponent or complete CW7 solution; the original preprint URL could not be fetched in this review. No worldwide priority claim.
