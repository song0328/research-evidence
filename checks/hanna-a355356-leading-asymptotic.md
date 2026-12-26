# Leading asymptotic of A355356

Let a_n=A355356(n), and A(q)=Σ_n a_n q^n be the diagonal substitution in Hanna's bivariate series. [Flowers, §8 Problem 2](https://github.com/lflowers01/oeis-a355350/blob/a77a723cb62fcc9ed475869a632bceea6918a6e6/paper/oeis-a355350.tex) asks its leading asymptotic. **Theorem:** a_n∼Cρ^(−n)n^(−3/2), with ρ≈0.28967628833 and C≈0.68568219. The growth factor ρ⁻¹≈3.45212929. Decimals approximate; the defining system is exact.

## Positive implicit equation
The source theta relation and Jacobi triple product give q²P(q)=(1−A⁻¹)∏_{m≥1}(1−q^m A)(1−q^m/A), P(q)=∏(1−q^m)^−1. Write t=1−A⁻¹ and λ_m=q^m/(1−q^m)². Pairing factors using A+A⁻¹−2=t²/(1−t) gives t=Φ(q,t), Φ=q²P(q)^3∏_{m≥1}[1−λ_m(q)t²/(1−t)]^−1. Geometric expansion is nonnegative; q-adic iteration gives the unique t(0)=0, with t₂=1,t₃=3. A=(1−t)^−1.

## Characteristic point
For 0<q<1, 0<t<1−q, the first product pole is t=1−q. H=t/Φ vanishes at both t boundaries, and its logarithmic derivative 1/t−∂_t logΦ strictly decreases from +∞ to −∞. Thus H has a unique interior maximum, continuous and strictly decreasing in q. The maximum tends to ∞ as q→0 (fixed t=1/2) and to0 as q→1 (Φ≥q²). Hence a unique interior (ρ,τ) satisfies τ=Φ(ρ,τ), Φ_t(ρ,τ)=1. Both Φ_q and Φ_tt are positive; the strict pole margin ensures product convergence in a larger polydisk, via geometric bounds on λ_m. The coefficients t₂,t₃ ensure aperiodicity. The [Flajolet–Sedgewick smooth implicit-function schema, theorem VII.3](https://algo.inria.fr/flajolet/Publications/book.pdf#page=484) gives t=τ−β√(1−q/ρ)+O(1−q/ρ), β=√(2ρΦ_q/Φ_tt) at the characteristic point. Composition and square-root transfer give C=β/[2√π(1−τ)²]. Numerically τ≈0.46178416195, β≈0.70411038.

## Bracket and replay
For q<0.3,t<0.5, truncate at K=24 with s=q^(K+1)/(1−q). Bounds: Φ_K≤Φ≤Φ_K/(1−5s), and the t-log-derivative tail ≤6s. At q0=0.28967628,t0=0.46178416 the rational upper bound for Φ is below t0. At q1=0.28967630, tlo=0.461784151, thi=0.461784152, the log-derivative bounds bracket the maximizer and Φ_K(q1,tlo)>thi. Hence 0.28967628<ρ<0.28967630. Formal power-series replay of the original theta identity validates coefficients through n300 with exact divisibility; separate positive-product iteration through n45 matches initial terms, a45=3674606584215498151799.

## Scope
[OEIS A355356](https://oeis.org/A355356), [A355350](https://oeis.org/A355350) and Flowers define the target. The transfer theorem is classical. Other related sequences, historical priority and external peer review are not claimed.
