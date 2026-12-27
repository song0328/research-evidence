# Finite abelian groups with stable maximal packings for every three-point set

We use the subfactor language of Hooshmand, [Subindices and subfactors of Z_n and k-index stability of finite groups](https://arxiv.org/html/2607.08805v2), especially §3 Problem II(b). A finite abelian group is 3-index stable when every three-element subset has maximal translation packs all of the same size. A pack \(B\) for \(A\) consists of pairwise disjoint translates \(A+b\), and maximal means inclusion-maximal. This note gives a classification only for finite abelian groups and three-element sets; it does not classify nonabelian groups, arbitrary k, or densities of unstable subsets. Historical priority is unconfirmed; the paper and finite abelian invariant-factor theorem are credited.

**Theorem.** Exactly the groups \(C_2^r,\ C_3^r,\ C_4\times C_2^r\) for \(r\ge0\), and the cyclic groups \(C_5,C_6,C_7,C_8,C_{11}\), are 3-index stable (trivial cases interpreted vacuously).

Translate \(A\) to \(\{0,a,b\}\). All forbidden differences lie in \(H=\langle a,b\rangle\). Thus maximal packs decompose independently over cosets of \(H\); instability in \(H\) extends to the whole group, and stability in \(H\) implies stability for this \(A\).

For cyclic orders at most 8, a three-point pack has size at most two. Either a singleton is maximal because no disjoint translate exists, or every singleton has an extension to size two. The same applies on every group of order at most 8. For order 11, normalize triples using translation and nonzero multiplication to \(\{0,1,t\}\). Reordering induces \(t\mapsto1-t,1/t\), with two orbits represented by 2 and 3. In the first case maximal packs have clockwise integer gaps from 3 to 5: two gaps cannot sum to 11 and four would exceed 11, so exactly three points. In the second case allowable nonzero differences are \(\pm4,\pm5\) and no two distinct allowable differences have allowable difference (check four residues); every maximal pack has two points. In cyclic order \(n=9,10\) or \(n\ge12\), the triple \(\{0,1,2\}\) has maximal packs with between \(\lceil n/5\rceil\) and \(\lfloor n/3\rfloor\) points, both attainable by choosing gaps in \([3,5]\). The endpoints differ in all these orders. This leaves cyclic orders \(1,\dots,8,11\).

Every finite abelian group has an element of order its exponent. Consequently the exponent is among these orders. For exponent 4, two order-four invariant factors imply a subgroup \(C_4^2\). For exponent 8, any extra cyclic factor implies \(C_2\times C_8\). For exponent 6, an extra Sylow factor implies \(C_2\times C_6\) or \(C_3\times C_6\). For exponent \(5,7,11\) a noncyclic group includes the corresponding square \(C_p^2\). All seven excluded groups have explicit unstable triple certificates below. Conversely a two-generated subgroup of \(C_2^r\) has size at most 4; of \(C_4\times C_2^r\) size at most 8 (at most one invariant factor of order 4). For \(C_3^r\), a two-generated subgroup is at most \(C_3^2\); in rank two, the forbidden nonzero differences for \(\{0,a,b\}\) are \(\pm a,\pm b,\pm(a-b)\). The allowed nonzero differences form the one-dimensional line \(\langle a+b\rangle\) minus zero, so maximal packs are exactly its complete cosets of three points. This proves all survivors are stable.

**Exact exclusions.** In \(C_d\times C_e\), encode \((i,j)\) as \(ie+j\), and set \(A=\{0,e,1\}\). Each displayed \(B\) has disjoint translates (union size \(3|B|\)) and every remaining translation intersects that union, hence is maximal. The two sizes in each row differ.

| Group | First B | Second B |
|---|---|---|
| C4×C4 | 0, 2, 8, 10 | 0, 5, 11 |
| C2×C8 | 0, 2, 4, 6 | 0, 2, 5 |
| C2×C6 | 0, 2, 4 | 0, 3 |
| C3×C6 | 0, 2, 4 | 0, 2, 9, 16 |
| C5×C5 | 0, 2, 8, 10, 16, 18, 24 | 0, 2, 8, 10, 17, 24 |
| C7×C7 | 0, 2, 4, 12, 14, 16, 24, 26, 28, 36, 38, 40, 48 | 0, 2, 4, 12, 14, 16, 24, 26, 28, 36, 39, 48 |
| C11×C11 | 0, 2, 4, 6, 8, 20, 22, 24, 26, 28, 40, 42, 44, 46, 48, 60, 62, 64, 66, 68, 80, 82, 84, 86, 88, 100, 102, 104, 106, 108, 120 | 0, 2, 4, 6, 8, 20, 22, 24, 26, 28, 40, 42, 44, 46, 48, 60, 62, 64, 66, 68, 80, 82, 84, 86, 88, 100, 102, 104, 107, 120 |

The certificates were independently rechecked by modular addition and all possible single extra translations; all 14 pass. This is direct maximality checking, not a search assumption. The four allowed-difference residues for the second order-11 orbit were also independently checked for absence of an allowable triangle. Earlier subfactor theory and the original stated open problem are prior inputs; no measured performance or historical-first assertion is made.
