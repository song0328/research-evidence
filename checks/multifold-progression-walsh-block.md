# Permutation-twisted products on progression-rich lists

**Scope.** For fixed $d\ge2$ and $\delta>0$, the support of multifold permutation-twisted products has size $\Omega_{d,\delta}(n^{d+1})$ when each of the (d) distinct-real lists contains an arithmetic progression of length at least $\delta n$. This is a structured subcase of the question posed by R. Carpenter, C. Defant and N. Kravitz, [On the number of permutation-twisted dot products](https://arxiv.org/html/2601.15276v3), Remark 2.3 (26 February 2026). Their Theorem 1.1 already gives the unrestricted two-list result. Their Remark 2.3 supplies the needed subset-sum bound for products of positive superadditive sequences. Neither the unrestricted multifold conjecture nor historical priority is established here.

## Proof

Write (m=d-1), (L=2^m). Identify the (L) rows of a block with binary vectors $t\in\mathbb F_2^m$, and put $\chi_a(t)=(-1)^{a\cdot t}$. Let (e_j) be the standard basis and $v=e_1+\cdots+e_m$. Each list provides (L) consecutive terms of a subprogression, with positive step (h_k) and midpoint (c_k). Assign the values in row (t) by
```
k > 1: c_k + (h_k/2) sum_{j=1}^m 2^(j-1) chi[e_j](t)
k = 1: c_1 + (h_1/2) [sum_{j=1}^{m-1} 2^(j-1) chi[e_j](t)
                         + 2^(m-1) chi[v](t)].
```
Both character-label sets are bases, so every progression term occurs once per factor. Compare this assignment to the assignment with the first factor alone translated by (e_m). Only its last character changes sign. The difference in row-product sums is
```
L m! 2^(m-1 + m(m-1)/2 - m) product_k h_k
= m! 2^(m(m-1)/2 + m - 1) product_k h_k.
```
Indeed, expanding the other (m) factors, the summed character is nonzero only if their selected labels sum to (v). To do that with at most (m) standard basis labels, all (m) must occur once. Their (m!) orderings have identical coefficient; all midpoint terms disappear.

To repeat the construction independently, let (N) be the shortest selected progression length. For $i=1,\ldots,\lfloor N/(2(L^2+L))\rfloor$, greedily reserve a block of (L) indices spaced by (i) in each progression. There are (N-(L-1)i) candidate starts, and the previously occupied (L(i-1)) indices forbid at most (L^2(i-1)) starts. The difference is positive throughout. Thus there are $\Theta_{d,\delta}(n)$ disjoint blocks, with independent swaps and fixed remaining rows. The attainable sums include a translate and nonzero rescaling of the subset sums of (i^d). Applying the cited positive-superadditive product estimate to (d) copies of (x(i)=i) proves the asserted lower bound.

For $d\ge3$, a two-row swap by itself cannot isolate the full interaction from all independent midpoint terms: an opposite-sign pair eliminates every odd-degree term, and for even $d\ge4$ preserving every quadratic coefficient forces the two signs to differ by simultaneous negation, which also preserves the full coefficient. The Walsh block avoids that particular obstruction.

## Verification scope

Exact integer checks confirmed legal row assignments and contrasts for 84 choices with $2\le d\le8$, 6096 total rows across paired assignments. Arbitrary offsets and varying positive steps were used. The finite checks support the calculation only; the combinatorial arguments above prove the stated scope. The proof is not peer-reviewed, and no general conjecture, performance gain, or priority claim is made.
