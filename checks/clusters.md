# Edge covariance on K₅ through K₁₀

An edge set A has weight q^components(A) λ^|A|, including isolated vertices in the component count. The claim concerns two distinct edges, a common λ > 0 and 0 < q < 1. The [comparison paper](https://arxiv.org/abs/2610.00549) is background. This finite check gives no conclusion for larger complete graphs or unequal weights.

For integer q ≥ n, color the vertices using q colors. Edges can be chosen freely within color classes only. Summing first over colorings counts each edge set exactly q^components(A) times. Group colorings by the partition of vertices into r nonempty color classes. There are q(q−1)…(q−r+1) color assignments to a given partition. With m within-class edges, multiply by (1+λ)^m. Call the sum Z. This polynomial identity extends to all real q by agreement at infinitely many integers.

Restrict the sum to partitions where the endpoints of a marked edge share a class, giving S. Requiring that edge present in A replaces its factor 1+λ by λ. Its marginal is λS / ((1+λ)Z). All choices of one edge give the same S by symmetry. For two marked edges let H be the sum requiring both endpoint equalities. Their joint probability is λ²H / ((1+λ)²Z). These formulas extend by the same polynomial argument after clearing denominators.

Thus S² − ZH > 0 is equivalent to strictly negative covariance. The script enumerates partitions by assigning colors in first-appearance order. It treats the two edge types separately. It substitutes q = t/(1+t) and multiplies by (1+t)^(2n). The resulting polynomial in λ and t has no negative coefficient and at least one strictly positive coefficient for each check. Because t and λ are positive, its value is positive.

Run [`python -I clusters.py`](clusters.py). At n = 10 the check visits 115,975 partitions and finds 1,338 and 1,208 positive coefficients for the adjacent and disjoint cases.
