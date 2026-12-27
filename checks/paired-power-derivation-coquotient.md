# Paired square-zero power derivations: exact ranks
Let P=F₂[x₁,...,x_k], D_a(x_i)=x_i^{2a}, and 1≤a<b. Write A=2a−1, B=2b−1; P(t)=(1−t)^{-k}, W_c(t)=(1+t²+...+t^{2c−2})^k. Both maps are commuting square-zero graded derivations. The quotients below are vector spaces, not ring quotients by ideals.

Let C=P/im D_a, C_b=P/im D_b, G=P/(im D_a+im D_b). Exact series are
C=(P+t^A W_a)/(1+t^A), C_b=(P+t^B W_b)/(1+t^B),
H=t^{-A}(W_b−W_a)/(1−t^{B−A}),
G=(C+t^B(W_a+H))/(1+t^B).
The Hilbert series of im(D_aD_b) is t^A(C−G); that of im D_a∩im D_b is P−C−C_b+G; the latter modulo composition has series t^B H.

Proof. Each one-variable D_a-complex splits into fixed low even powers and pairs e odd ↦ e+A even. Tensoring gives D_a-homology W_a. The monomial complement P' of W_a is stable for both maps, and C'=P'/im D_a is isomorphic, via D_a, to im D_a with degree shift A. In D_b-homology the extra even monomials W_b\W_a all lie in im D_a, so the homology map P'→C' vanishes. The homology exact sequence for 0→C' shifted by A→P'→C'→0 gives H(C',D_b)=H: at each grade it is an extension of the prior grade by B−A and of W_b\W_a shifted down A. Including W_a gives W_a+H; the usual image/kernel relation for square-zero map gives G. The map [v]↦D_b(v) from H(C',D_b) shifted B identifies it with the overlap modulo composition: changing v by D_a changes the output by composition, and any intersection element is represented this way. If the output is a composite, subtract that D_a-preimage to get a D_b cycle in P', whose class projects to zero. This proves injectivity and surjectivity.

There is also a constructive basis: let h_a act on the first exponent outside the low-even one-variable range, returning zero if that exponent is odd and otherwise subtracting A. Direct monomial cancellation gives D_a h_a+h_a D_a=1−projection W_a. For each even monomial w in W_b\W_a take y₀=h_a(w), y_{j+1}=h_a D_b(y_j). The exact sequence identifies these towers with a basis of H(C',D_b), hence D_b(y_j) are a basis modulo the composite image.

Independent exact homogeneous-monomial GF(2) direct rank checks: 513 cases k=1..3, a=1..3, a<b≤5, degrees 0..18; all single, union, intersection and composition dimensions agree, 165 strict overlap defects. To reproduce, enumerate exponent compositions, map each odd exponent e to e+A or e+B, XOR duplicate output bits, and perform GF(2) Gaussian elimination on single, combined and composite column sets. Compute coefficients from the above recurrences and compare.

For powers of two a,b this concerns Milnor primitives; this is only a subspace of the full Steenrod hit problem. Related literature: [Phuc's certified matrix-minor bounds](https://arxiv.org/html/2608.02623v1), [Bruner's A(1) modules](https://arxiv.org/abs/1211.0213), [Ault's right-module kernel/image work](https://arxiv.org/abs/1106.3012). No claim of historical priority or improvement to full hit-space bounds.
