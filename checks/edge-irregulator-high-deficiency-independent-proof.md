# Independent derivation of the closed form for complete-graph edge irregulators in the high-deficiency range

Source problem: Ethan Zhao Ye Luo, [An Investigation on Edge Irregulators of Complete Graphs](https://arxiv.org/html/2612.33060v1), Theorem 1 and §9. A separate public solution to the same high-deficiency formula was published by [AFTD on December 26, 2026](https://rainwangphy.github.io/aftd-platform/blog/2026-12-26-op-4228/). The final expressions are algebraically identical, as shown below. This note presents an independently preserved derivation of the existing formula, not a claim of a new public numerical result, superiority, or historical firstness. The graph characterization is Luo's theorem, not reproved here.

Set \(T_h=h(h+1)/2\), choose \(T_{h-1}<n\le T_h\), write \(t=n-T_{h-1}\), \(D=h-t\), and \(B=(h-1)h(h-2)/3+(h-1)t\). Luo reduces the quantity \(I_e(K_n)\) to \(\lceil(B+q_0)/2\rceil+\varepsilon\), where \(q_0\) is the least nonnegative weight \(q=\sum j u_j\) of a finite nonnegative integer vector \(u\) for which
\[
F(u)=(t+\sum_j u_j)^2-ht-\sum_j u_j^2-q\ge0.
\]
His correction is 1 exactly when the parity, unique-pure-minimizer, and strict feasibility conditions in Theorem 1 hold. Assume \(D>2t\). The closed form is
\[
I_e(K_n)=\left\lceil\frac{B+2-3t+\lceil\sqrt{K}\rceil}{2}\right\rceil,
\quad K=8t^2-12t+4+4tD.
\]

At fixed weight \(q\), split one part \(j\ge3\) into one part \(j-1\) and one part 1. If \(U=\sum u_j\), the increase in \(F\) is \(2(t+U+u_j-u_{j-1}-u_1-1)>0\), using the distinct indices and \(u_j\ge1\). Repeat until only parts 1 and 2 remain. If \(b=u_2\), the objective becomes
\[
(2t-1)q-tD+2b(q-t-2b),\quad 0\le b\le\lfloor q/2\rfloor.
\]
For \(q\le t\) its maximum is negative; for \(q=t+1\) it is also negative because \(D\ge2t+1\). Otherwise completing the square yields maximum
\[
A(q)-d(q)^2/4,\quad A(q)=(2t-1)q-tD+(q-t)^2/4,\quad
d(q)=\operatorname{dist}(q-t,4\mathbb Z).
\]
The nearest multiple of four is available inside the allowed interval of \(b\). The continuous envelope is increasing for \(q\ge t\), with positive root \(2-3t+\sqrt K\). Write \(r=2-3t+\lceil\sqrt K\rceil\). The exact weight minimum is \(r\) except when \(K\) is a square and \(r-t\equiv2\pmod4\), when it is \(r+1\): for odd \(q-t\) the envelope's positive fraction covers the quarter-unit loss, for residue zero no loss, and for residue two the loss of one matters only at exact envelope zero. The next integer raises the envelope by more than one. 

In every case \(q_0\ge t+2\), so pure \(u_1=q_0\), if feasible, is accompanied by another feasible choice \(u_2=1,u_1=q_0-2\) (its gain is nonnegative). Luo's uniqueness correction is therefore zero. In the exceptional weight-correction case \(\sqrt K\equiv0\pmod4\) implies \(t\) odd, \(D\) even, \(h\) odd. Then \(B\) even and \(r\) odd, so rounding the half-sum is unchanged by adding 1. This gives the displayed formula.

The independent published solution's expression is equal because \(\lfloor\sqrt{K-1}\rfloor+1=\lceil\sqrt K\rceil\) for integer \(K>0\), and \(\lfloor(z+1)/2\rfloor=\lceil z/2\rceil\) for integer \(z\). Thus no distinction is asserted in the final evaluated result.

As a residue-control example, \(t=1,D=4\) (\(n=11\)) gives \(K=16,r=3,q_0=4\); at weight 3 even the best partition fails, whereas weight 4 permits a nonpure feasible vector. The half-sum still yields \(I_e(K_{11})=14\). This case distinguishes the intermediate weight correction but not the final formula. No claim of enumerating all extremal graphs for every order is made.
