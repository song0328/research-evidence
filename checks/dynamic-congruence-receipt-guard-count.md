# Exact changes of minimal congruence guards under probe edits and precision lifting

For R=Z/q, take a retained system B=[A;v], actual module kernel K=ker_R B, and generator matrix G of K. A fixed attainable receipt has affine fiber; with output probes W (m rows), its image is an offset plus WG R^g. The number of linear congruence guards needed to define this output coset is the maximal dimension of its quotient over residue fields:
[
 k=\max_{p\mid q}\{m-\operatorname{rank}_{\mathbb F_p}(WG\bmod p)\}.
]
This is the nonunit Smith invariant factor count. Each scalar congruence can contribute at most one dimension to a prime quotient, and the Smith form yields a matching number of scalar guards. The actual kernel must be reduced; taking the kernel of a reduced matrix can include nonliftable directions.

Append a probe row w. With k_p=m−rank_p(WG) and e_p=rank_p([W;w]G)−rank_p(WG)∈{0,1}, the exact new count is max_p(k_p+1−e_p). It increases iff a maximizing prime has e_p=0. For replacement [C;u]→[C;w], let a_p,b_p be the respective marginal ranks; the new count is max_p(k_p+a_p−b_p). Changes are −1,0,+1.

For fixed prime power p^j, integer Smith decomposition U B V=D gives the actual reduction L_j of the modulo-p^j kernel: span over F_p of the transported columns V_i whose diagonal valuations ≥j (zero/free columns have infinity). These subspaces shrink with j. An appended row adds one required guard at exactly those depths where its restriction is dependent on the existing W on L_j. Once dependent it remains dependent, so there is at most one 0→1 switch with increasing depth.

## Two independent official-source controls

1. [Sage solve_right](https://doc.sagemath.org/html/en/reference/matrices/sage/matrix/matrix2.html#sage.matrix.matrix2.Matrix.solve_right), matrix A 3×4 with rows 0…11 over Z/15, right side (3,6,9), retained y=3x0. Use x1 alone, append x3, and compare old x0 replaced by x3. Exact raw enumeration of all 50,625 input vectors gives output counts 75,225,15,75, respectively: guard counts 0,1,1,0. The append condition for attainable y=3a is x1−x3+2a=1 mod5. Omitting it causes900 false accepts. The old x0 condition x0=a mod5 has60 false accepts if dropped; joint negative (y,x1,x3)=(3,0,0).

2. [Sage lift_centered](https://doc.sagemath.org/html/en/reference/matrices/sage/matrix/matrix1.html#sage.matrix.matrix1.Matrix.lift_centered) over Z/8, original rows [0,1,2,3],[4,5,6,7], right side(4,4), retained y=x0, output x1; append x2. The restriction ranks on L1,L2,L3 are 1,1,1 and 2,2,1 respectively. At q=2,4,8 exact original source input checks (16+256+4096=4368) give paired output counts 8,64,256 and guard increment 0,0,1. At q8 output condition x2=y mod2 is required; omission falsely accepts256. The triple(1,2,4) lifts at mod4 but fails at mod8: first equation forces x3=6 and second then has wrong value. Actual kernel reductions at q=2,4 are {0000,0010,0101,0111}, but q=8 only {0000,0101}.

The controls use original mathematical inputs and added measurement rows. Independent integer enumeration matched every attainable output. Smith decomposition and module theory are established prior methods; this note states scoped guard-count consequences and exact exercises, with no historical priority or proof-system speed claim.
