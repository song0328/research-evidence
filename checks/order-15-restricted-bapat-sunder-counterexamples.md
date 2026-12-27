# Exact order-15 restricted Bapat–Sunder counterexamples

**Scope.** The restricted versions of conjectures 3 and 4 in Pioge, Pietrasz, Seron, Novo and Cerf, [arXiv:2508.00111v1, §5](https://arxiv.org/html/2508.00111). Their work gives an order-16 example. We give exact explicit order-15 witnesses for these already-disproved restrictions: complex Hermitian first factor, real Rayleigh direction, positive real PSD second factor. The search was seeded from their order-16 Gram matrix; the exact integer witness below is a distinct order-15 matrix. Chalmers [arXiv:2611.23269v2](https://arxiv.org/html/2611.23269) treats the different condition that the first matrix itself be real, of order 32; that result is not improved here. No minimum order, worldwide priority, or unrestricted new conjecture refutation is claimed.

## Exact input and claims
X is complex 2×15. Each list is one column in order [Re first, Im first, Re second, Im second].
[[9,11,3,0],[-7,6,11,6],[7,13,-3,3],[-5,-3,13,6],[9,9,8,2],[5,1,-6,-13],[9,8,3,8],[8,-6,7,-9],[-10,-1,10,4],[-12,4,4,-7],[-6,7,2,-12],[-4,13,3,-5],[6,7,-2,12],[3,-7,8,-10],[-11,7,6,4]]
v real integer vector:
[5,-19,8,-37,16,-32,26,28,-22,-13,-29,-10,44,43,-8]
A=X*X (conjugate transpose). B=10000 J+vv^T, also real PSD and entrywise strictly positive since |v_i|≤44. Both ranks 2, X first two columns are independent (second column first coordinate differs nontrivially), v nonconstant. Note neither first A nor its real part is claimed entrywise nonnegative. B can be normalized to a correlation matrix without changing inequality by positive diagonal congruence.

P=per(A)=6974116874439608697953345713634386526208000
R=v^T F_A v=70044929625634222471064125182758207312980992000
||v||²=10002
R−P||v||²=289812647489256274134761354987073277848576000>0.
Therefore λ_max(Re F_A)>per(A), Conj4 false at order15. Approx ratio1.004154715238741 for this integer v (not optimal eigenvalue).
per(A∘B)=17993800196924673091023556561844072002843644478214574284736746774355945989602231932356690203115520000000
per(A)∏ B_ii=17925899088406685807112594876328144983307611943556400448228447922209724310954718206795655434731520000000
difference=67901108517987283910961685515927019536032534658173836508298852146221678647513725561034768384000000000>0, ratio1.00378787742713. Therefore Conj3 false at order15, explicit integer B without limiting argument.

## Two independently implemented exact checks
(1) Gram coefficient method. For list of d-component column vectors w_j define polynomial p_w(x)=∏_j Σ_l w_{lj}x_l. Permanent of rectangular cross Gram between two same-length vector lists u,w is Σ_α α! conjugate(c_α(u)) c_α(w), because expansion chooses row-to-coordinate and column-to-coordinate allocations with matching occupancies; α! bijections pair equal coordinates. For same list per is nonnegative norm. Compute full A from Gram columns. For minor deleting row i and column j use missing-i list conjugate coefficients and missing-j list coefficients. F_{ij}=A_{ij} times minor inner product. Exact integer complex pair sums; every F row summed exactly to P+0i. R exact as given. For A∘B use rank4 list w_i⊗(100,v_i), Gram identity guarantees exact. Every count uses BigInt; no float in proof verification.
(2) Independent full subset permanent DP on actual 15×15 Gaussian integer matrix, with derivative at z=0 of M_ij(z)=A_ij(1+z v_i v_j). DP[S] stores permanent of first |S| rows into columns S, D[S] stores coefficient z. Initial DP[0]=1,D[0]=0. For j outside S, i=|S|:
 DP[S∪{j}]+=DP[S]A_ij;
 D[S∪{j}]+=D[S]A_ij+DP[S]A_ij v_i v_j.
Full D equals derivative Σ_σ (∑_i v_i v_{σ(i)})∏ A_{iσ(i)}=v^T F_A v. This directly checks both P and R without factorial Gram identity. Independently run ordinary subset DP on M=A∘B. Each DP exactly 2^15 states and 15·2^14 transitions; all complex operations as Gaussian BigInt. Output P and R and H exactly matched method 1, imaginary parts 0. Exact v norm and B diagonal product checked. All numerical certificates here are exact integer calculations; this is not a formal proof-assistant result.
