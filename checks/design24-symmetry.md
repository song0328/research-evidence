# Simple 4-(24,12,30) Designs: Block-Transitive Symmetry Ruled Out

## Result
A simple 4-(24,12,30) design cannot be block-transitive: symmetries of orders 11, 13, 17 and 19 are excluded in the stated proof.

## Source and scope
Primary/relevant source: https://arxiv.org/html/2612.00648v1

Existence of the design remains open. This is a scoped research result; historical priority has not been established. Not peer reviewed.

## Proof and reproducible evidence
**Theorem 1:** every simple 4-(24,12,30) design has automorphism group with order not divisible by 11,13,17,19. This is a hand argument purely from fixed-block congruences.
For any order-p automorphism, its induced action on blocks through any fixed t-set Q partitions them into orbits of length p or1. Thus the number of invariant blocks through Q is congruent to lambda_t modulo p. Simple design means no duplicates. Order prime p=13,17,19 on 24 points has one p-cycle and 24−p fixed points, no invariant 12set at all (cycle too large, fixed points <12). But number of blocks b=644 has residue7,15,17 respectively, contradiction.
Order11 has two cases.
(1) Two 11-cycles and two fixed points. For a fixed point q, an invariant 12set through q consists of one of two full cycles plus q; so at most two. The fixed-block count through q must be congruent to lambda1=322≡3 mod11, impossible.
(2) One 11-cycle and 13 fixed points X. For any 4-set Q⊂X, invariant 12sets containing Q cannot include whole cycle (then only one fixed point), hence must equal X\{x} with x∉Q. Only nine candidates. Required count lambda4=30≡8 mod11 forces exactly8 selected. Let S⊂X be omitted points of selected all-fixed blocks. For every 4-set Q⊂X, |S\Q|=8. Compare Q=C∪{x} and Q'=C∪{y}, C any common 3-set disjoint from x,y. This gives 1_{x∈S}=1_{y∈S} for all x,y, so S empty or all X. Counts would be0 or9, not8. Contradiction. Cauchy's theorem converts forbidden prime-order elements into excluded prime divisors.

**Theorem 2:** no such design admits a 2-transitive point automorphism group, a 2-homogeneous point automorphism group, a block-transitive automorphism group or a flag-transitive automorphism group.
Kantor's classification §2: the only possible simple socles of degree24 2-transitive groups are A24, PSL(2,23), M24. Affine case needs prime-power degree, not24. Projective degree formula has no other solution 24 (for d>=3, check q=2,3,4 and q>=5 gives minimum31), unitary/Ree q³+1 and Suzuki q²+1 not24, symplectic 2^{2n−1}±2^{n−1} not24; sporadic exceptions listed. All three orders divisible11 (A24 factorial/2, PSL order6072, M24 order244823040), contradict theorem1. 2-homogeneous on even degree implies 2-transitive: if not 2-transitive, there are two opposite ordered-pair orbits, one defines a vertex-transitive tournament with common out-degree (24−1)/2, impossible integer. 
If G block-transitive, each point orbit size v_i meets each block in constant k_i. Incidence count 644*k_i=322*v_i gives k_i=v_i/2. Counting pairs in the orbit, 644*C(k_i,2)=154*C(v_i,2) ⇒161(v_i−2)=154(v_i−1) ⇒ v_i=24. Thus point-transitive. Block-transitive also gives 644 divides |G|, so order23 element exists (644=28*23). On 24 points such element is a 23-cycle with one fixed point. The stabilizer of that point contains the 23-cycle, transitive on remaining points; together with point-transitivity this yields 2-transitivity, impossible. Flag-transitive implies block-transitive. More generally, any point-transitive automorphism group has order not divisible by23. Not all point-transitive groups excluded.

## Independent verification and limitations
Kantor primary degree24 classification https://gladstone.uoregon.edu/~kantor/PAPERS/homogeneousdes.pdf §2. Exact all8192 omitted fixed-point subsets, PSL(2,23) orbit sizes independent, no construction/existence claim.
