# Quadratic occupation time for critical open Jackson networks

## Statement and prior work

For a finite-node irreducible open Jackson network, assume its traffic intensities obey $0<\rho_i\leq1$. Let $B=\{i:\rho_i=1\}$, $k=|B|\geq3$, and $A_n=\{x:\sum_{i\in B}x_i\leq n\}$. Constants $c,C>0$ depending on the network, but not on the integer $n\geq0$, satisfy

$$
c(n+1)^2\leq\mathbb E_0\int_0^\infty\mathbf1_{A_n}(Q(t))\,dt
=\sup_x\mathbb E_x\int_0^\infty\mathbf1_{A_n}(Q(t))\,dt
\leq C(n+1)^2.
$$

The upper bound addresses the conjecture following Theorem 1.3 of Serguei Popov, *Recurrence and transience of open Jackson networks with balanced nodes*, arXiv:2609.31183v1 (25 September 2026), https://arxiv.org/html/2609.31183v1. Popov establishes the recurrence classification and an occupation upper bound of order $(n+1)^k$. We use his routing-base decomposition and balanced-queue corrector, standard product-form equilibrium and elementary Nash/Poincaré estimates. The contribution is the quadratic occupation bound, with a matching lower bound for each network from the empty state; this is not a historical priority claim, an explicit Lyapunov construction, or a field-performance result.

## 1. Order and invariant measure

Write $\lambda=a+\lambda P$ for the traffic equations and $\rho_i=\lambda_i/\mu_i$. The invariant (generally infinite) measure is $m(x)=\prod_i\rho_i^{x_i}$, normalized by $m(0)=1$. All total jump rates are bounded by $\Lambda=\sum_i(a_i+\mu_i)$.

Use the same arrivals and service-attempt clocks with the same routing marks for two states $x\leq y$. A service attempt at an occupied node in both chains changes both in the same way. If only the upper chain is occupied there, its decrease cannot go below the empty lower coordinate, and its destination can only increase. Thus coordinate order is preserved. Since $A_n$ is decreasing, its probability at every time is maximized by starting at zero; Tonelli gives the occupation supremum.

## 2. Comparison with axis energy

Adjoin the outside node $*$, set $e_*=0$, and define traffic flow between distinct routing vertices by $F(*,i)=a_i$, $F(i,j)=\lambda_i p_{ij}$, and $F(i,*)=\lambda_i p_{i*}$. Traffic balance makes this flow divergence free. A jump from $z+e_i$ to $z+e_j$ has its rate multiplied by $m(z+e_i)$ equal to $m(z)F(i,j)$; the external-arrival case uses $m(z)$ directly. Hence the real quadratic Dirichlet form is

$$
\mathcal E(f)=\frac12\sum_{z\geq0}m(z)\sum_{i\ne j} F(i,j)
  (f(z+e_i)-f(z+e_j))^2.
$$

The adjoint has the same quadratic form. Fix a routing-support path between the outside node and each coordinate; irreducibility supplies such a path. Telescoping differences *at the same base state $z$* and applying Cauchy–Schwarz bounds the coordinate-edge energy

$$
\mathcal D(f)=\sum_z m(z)\sum_i(f(z+e_i)-f(z))^2\leq C_0\mathcal E(f).
$$

There are finitely many paths and all chosen positive flows have a positive minimum. These identities extend from finite-support functions to $L^2(m)$: bounded rates and invariance bound the off-diagonal rate operator on $L^2(m)$ by $\Lambda$ using weighted Cauchy–Schwarz, and bound the diagonal similarly. Both semigroups are positive and contractive on $L^2(m)$ and preserve the mass of nonnegative $L^1(m)$ functions.

## 3. A defective effective-dimension Nash inequality

Write $x=(b,s)$ for balanced and stable coordinates. The stable product measure $w(s)=\prod_{i\notin B}\rho_i^{s_i}$ has finite mass $W$, and $\pi=w/W$ is a product of geometric distributions. Its Poincaré constant for coordinate differences is finite. For completeness, in a geometric law with parameter $\rho<1$, choose $\theta\in(\rho,1)$. Telescoping $g(n)-g(0)$ with weights $\theta^j$ and summing against $(1-\rho)\rho^n$ bounds the variance by

$$
\frac{\rho}{(1-\theta)(1-\rho/\theta)}
\sum_{j\geq0}(1-\rho)\rho^j[g(j+1)-g(j)]^2.
$$

Variance decomposition tensorizes the estimate. For $f\geq0$ set $g(b)=\mathbb E_\pi f(b,S)$ and $M=\|f\|_{L^1(m)}$. Then $\|g\|_1=M/W$, $\mathcal D_B(g)\leq\mathcal D(f)/W$ by Jensen, and

$$
\|f\|_{L^2(m)}^2\leq W\|g\|_2^2+C_1\mathcal D(f).
$$

On the balanced lattice orthant the elementary Nash inequality is

$$
\|g\|_2^{2+4/k}\leq C_2\mathcal D_B(g)\|g\|_1^{4/k}.
$$

One derivation is to reflect to $\mathbb Z^k$ and compare $g$ to its average over a cube of side $R$: the averaged norm is at most $\|g\|_1R^{-k/2}$, and the difference norm is at most $kR\sqrt{\mathcal D_B(g)}$ by telescoping shifts. Optimize over integer $R\geq1$; if the energy exceeds $\|g\|_1^2$ the estimate is immediate. Reflection changes norms by bounded factors and finite-support approximation completes the argument.

Together these give

$$
\|f\|_{L^2(m)}^2\leq C_3\big[\mathcal E(f)^{k/(k+2)}M^{4/(k+2)}+\mathcal E(f)\big].
$$

The added linear term matters. A point mass deep in a stable coordinate is a negative control against a pure dimension-$k$ Nash inequality, since its $m$-mass tends to zero.

## 4. Occupation upper bound

For either the forward or adjoint semigroup $T_t$, suppose $f\geq0$, $M>0$, and $\|f\|_2^2\leq M^2$. Define $u(t)=\|T_t f\|_2^2/M^2\leq1$, $e(t)=\mathcal E(T_t f)/M^2$. Differentiating in $L^2(m)$ gives $u'=-2e$. The defective inequality and $u\leq1$ imply $e\geq c_0u^{1+2/k}$ by splitting $e\leq1$ and $e\geq1$. Integration gives

$$
\|T_t f\|_2\leq C_4M(1+t)^{-k/4}.
$$

Apply this to $f=\mathbf1_{\{0\}}$ and $f=\mathbf1_{A_n}$, which both satisfy the initial norm condition because $m(A_n)=W\binom{n+k}{k}\geq1$. At the time midpoint,

$$
P_t\mathbf1_{A_n}(0)
=\langle P_{t/2}^{*}\mathbf1_{\{0\}},P_{t/2}\mathbf1_{A_n}\rangle_m
\leq C_5(n+1)^k(1+t)^{-k/2}.
$$

Use the bound 1 before time $(n+1)^2$. Since $k>2$, the tail integral beyond that time is also $O((n+1)^2)$. The order coupling gives the uniform initial-state upper bound.

## 5. Matching lower bound from zero

Stable-coordinate expectations starting at zero are uniformly bounded. Dominate them by a stable-only network with the same internal routing and additional external arrivals from every marked balanced-node service-attempt stream, including attempts at empty balanced queues. The external rate is $a_j+\sum_{i\in B}\mu_i p_{ij}$. Since $\mu_i=\lambda_i$ on $B$, the stable-only traffic rates are the original stable traffic rates and each load is below 1. Start the dominating network at its geometric product equilibrium and use the same stable service clocks and arrivals. The preceding order argument bounds the original stable population mean uniformly in time.

Use the balanced-coordinate corrector from Popov's Lemma 5.1. Let $\Gamma_{ji}$ be the probability that the routing chain starting at $j$ first hits the balanced set at $i$, with the outside state absorbing, and set $\Gamma_{ji}=\mathbf1_{j=i}$ for $j\in B$. Put $Y_i(x)=x_i+\sum_{s\notin B}x_s\Gamma_{si}$. Its jumps have size at most one, and the traffic equations and harmonicity of $\Gamma$ at stable nodes give

$$
LY_i(x)\leq\mu_i\mathbf1_{\{x_i=0\}}.
$$

Thus $L(Y_i^2)\leq2\mu_iY_i(x)\mathbf1_{\{x_i=0\}}+\Lambda$. On the indicated face $Y_i$ is bounded by the stable population. Dynkin's formula and the uniform mean bound yield $\mathbb E_0Y_i(Q(t))^2\leq C_it$. Localization is justified because the bounded jump rate dominates the jump count by a Poisson variable on every compact time interval and jumps of $Y_i$ are bounded. Since $Y_i\geq x_i$ and $Y_i(0)=0$,

$$
\mathbb E_0\left(\sum_{i\in B}Q_i(t)\right)^2\leq C_6t.
$$

For $n\geq1$, Markov's inequality gives probability at least $1/2$ of $A_n$ up to a constant times $n^2$. Integrate for the lower bound. For $n=0$, the positive expected holding time at zero supplies a positive constant. This proves the stated quadratic order.

## Verification and limits

The proof is deterministic and applies to the specified mathematical network. It does not claim a uniform lower bound from all initial states, resolve the separate explicit Lyapunov-construction question, or establish deployment performance. The upper estimate uses normalized bounded initial $L^2$ mass rather than assuming uniform heat-kernel density starting at a distant point in stable coordinates. The conjecture, routing-base and corrector ingredients are attributed to Popov and the analytic estimates to classical Nash/product-form arguments. No historical priority or peer-review assertion is made.
