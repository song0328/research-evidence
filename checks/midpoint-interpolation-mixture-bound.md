# A nonreversible mixture bound for the midpoint interpolation shuffle

## Result and scope
For the unglued midpoint interpolation shuffle on an even deck of size \(n\), with binomial cut law, the total-variation mixing time at any fixed positive accuracy is \(O(n^{3/2}\log^9 n)\). This improves the \(O(n^{5/2}\log n)\) upper bound of [Jiang, arXiv:2611.02092v1](https://arxiv.org/html/2611.02092v1), Theorem 3.4, in this model. The entropy lower bound remains unchanged. The proof uses the published [Morris bound for every even Thorp deck](https://arxiv.org/abs/0802.0339), \(O(\log^4 n)\). These works and standard Hilbert contraction and convolution tools are credited. This is a scoped upper bound, not the true mixing scale, a cutoff theorem, a bound for glued shuffles, or a historical-priority assertion.

## Mixture lemma
Let \(A,B\) be contractions on a Hilbert space, \(0<p\le 1\), \(Q=pA+(1-p)B\). Let \(V\) be a common invariant closed subspace, and suppose \(\|A^L|_V\|\le\rho<1\) for an integer \(L\ge1\). For \(f\in V\), set \(f_j=Q^j f,\ \delta_j=\|f_j\|^2-\|Q f_j\|^2\ge0\), and \(D_L=\sum_{j<L}\delta_j=\|f\|^2-\|Q^L f\|^2\).

The variance identity
\[
\|x\|^2-\|Qx\|^2 = p(\|x\|^2-\|Ax\|^2)+(1-p)(\|x\|^2-\|Bx\|^2)
 +p\|Ax-Qx\|^2+(1-p)\|Bx-Qx\|^2
\]
shows \(\|(Q-A)f_j\|^2\le\delta_j/p\). Telescoping the difference of powers in the order
\[
Q^L-A^L=\sum_{j<L}A^{L-1-j}(Q-A)Q^j
\]
and Cauchy–Schwarz give \(\|(Q^L-A^L)f\|^2\le LD_L/p\).
Consequently
\[
\|f\|\le\|Q^Lf\|+\sqrt{D_L}
\le\rho\|f\|+(1+\sqrt{L/p})\sqrt{D_L}.
\]
Thus \(D_L\ge (1-\rho)^2\|f\|^2/(1+\sqrt{L/p})^2\). When \(\rho\le1/2\), \(L/p\ge1\) gives \(\|Q^L|_V\|^2\le1-p/(16L)\). No commutativity, reversibility, or consecutive occurrence of \(A\) is used. For completeness, putting \(F=(I-A^*A)^{1/2}\) gives \(\|FQ^jf\|^2\le\delta_j/p\) and \(\|F(A^j-Q^j)f\|^2\le jD_L/p\). Sum the squared triangle inequality over \(j<L\) to obtain \(\|f\|^2-\|A^Lf\|^2\le[2+L(L-1)]D_L/p\).

For finite group-convolution Markov chains with uniform equilibrium, Young's inequality bounds the mean-zero \(L^2\) norm of a reference component after \(L\) rounds by twice its TV distance from uniform. Choose \(L=t_{\rm mix}^{A}(1/4)\); then \(\rho\le1/2\). Applying the block norm bound to densities (the adjoint chain has the same reference norm), with group size \(N\), gives
\[
d_{\rm TV}(Q^{kL},\mathrm{unif})\le \tfrac12\sqrt{N-1}\exp[-kp/(32L)] .
\]
In particular, for \(0<\varepsilon\le1/2\) and \(N\ge2\),
\[
t_{\rm mix}^Q(\varepsilon)\le L\max\{0,\lceil(16L/p)\log((N-1)/(4\varepsilon^2))\rceil\}.
\]

## Midpoint application
For \(n=2m\) and an unglued balanced cut of \(m\) cards, midpoint coordinates match pairwise. Each of the \(m\) pairs is independently interleaved in either order, exactly the Thorp shuffle. Other cut laws are mixtures of permutation convolutions and hence contractions with the same uniform equilibrium. Taking \(p=\mathbb P(K=m)>0\), \(N=n!\), and the Morris bound \(L=O(\log^4 n)\) proves
\[
t_{\rm mix}(\varepsilon)=O(p^{-1}\log^8 n\,[n\log n+\log(1/\varepsilon)]).
\]
For binomial cuts, \(p\sim\sqrt{2/(\pi n)}\), yielding the displayed upper bound at fixed accuracy for every even \(n\). No positive probability for a neighboring cut is needed; arbitrary other cuts remain in the actual mixture. We do not claim interspersed operations can never slow the fast component.

## Why the quadratic loss is real
On binary strings of length \(d\), use opposite cyclic rotations \(V,V^{-1}\) and fair refresh \(E\) of coordinate 0. Each of \(A=EV,B=EV^{-1}\) mixes in \(d\) rounds. Yet \(Q=(1-2p)I+pA+pB\), \(0<p\le1/2\), acts on the degree-one characters excluding coordinate 0 as a lazy nearest-neighbor walk on a path with absorbing boundary. The sine combination at indices \(1,\dots,d-1\) has eigenvalue \(1-2p+2p\cos(\pi/d)\), mean zero, and maximum at the all-zero string. Its expectation gives TV at least half this eigenvalue to the \(t\)-th power. For fixed accuracy below \(1/2\), this yields \(\Omega(d^2/p)\) as \(d\) grows. Thus the quadratic reference-clock cost can be necessary for general nonreversible mixture relaxation, not an assertion of a sharp midpoint bound.

## Exact checks
A fresh independent integer-arithmetic control tested 1,344 transport and energy inequalities on sizes 3–9 with independently generated permutation mixtures, without numerical eigenvalue fitting; no failures. The proof is the Hilbert identity above, not the finite controls. No empirical runtime or physical shuffling result is asserted. 
