# Bounds on the number of inclusion-minimal forts

**Scope.** Let M(G) count nonempty inclusion-minimal forts: a nonempty vertex set F is a fort when every vertex outside it has zero or at least two neighbors in it. Minimal means inclusion-minimal, not minimum cardinality.

For the d-dimensional hypercube Q_d with N=2^d, we establish, as d→∞,

**2^(N^(1−o(1))) ≤ M(Q_d) ≤ 2^((log₂ φ + o(1))N),** where φ=(1+√5)/2.

The upper bound holds for any sequence of finite simple d-regular graphs with d→∞. In particular, log₂(log₂ M(Q_d))/log₂ N→1. This does not determine the exact exponential growth rate or classify all minimal forts. Historical priority has not been established.

## 1. Lower bound: connected cuts

Let m be even and H lie in the even bipartition class of Q_m, with every odd vertex having zero or two neighbors in H. Make a graph Γ on H by connecting each pair of H-neighbors of an odd vertex of degree two into H. For nonempty A⊆H, put B={y: |N(y)∩A|=1} in the odd class.

Over F₂, hypercube adjacency T satisfies T²=mI+2A₂=0, where A₂ is distance-two adjacency. Thus 1_B=T1_A and every even vertex has an even number of B-neighbors. In Q_(m+1) form F(A)=(A×{0})∪(B×{1}). All selected vertices have even total parity. An outside odd vertex (y,0) sees zero or two selected vertices. An outside odd vertex (x,1) sees an even number of B-neighbors plus 1_A(x). Hence F(A) is a fort precisely when each a∈A has a neighbor in Γ outside A. A positive boundary-neighbor count is necessarily even.

Assuming this boundary condition, F(A) is inclusion-minimal precisely when Γ[A] is connected. For each internal Γ edge, the corresponding odd row in layer zero has exactly two endpoints in F(A), so their membership in a subfort must agree. For a boundary midpoint, the layer-zero odd row has exactly one endpoint in A and its associated vertex in B×{1}; membership must agree too. Connectedness forces every nonempty subfort to equal F(A). Conversely, a proper connected component A₀ of Γ[A] has the same boundary condition and B(A₀)⊆B(A), giving a proper subfort.

### Many connected cut choices

We use a published existence theorem for primary extended 1-perfect trades, not a new coding-theory construction. At length 2^r, r≥4, the known primary half-volume trade gives a union H_r of size 2^(2^r−r−1), every odd row meeting zero or two points, and a connected pair graph. This follows from the trade property, the size of an extended perfect code, and the primary/connected characterization in Krotov [2, §3 Corollary 2 and §7]. For r=1,2,3 use the simple paired-bit construction, with at least that many points.

For even m≥2, write m=Σ_(r=1)^R b_r 2^r, where b_r∈{0,1} and R=floor(log₂ m). Take the product of the selected H_r. Odd rows still meet zero or two points: if neighboring the product, exactly one factor has odd parity and other factors are in their H_r. Distance-two pairs differ inside one factor, hence the pair graph is a product of connected pair graphs. Its size is at least 2^(m−R(R+3)/2).

Append two paired-bit coordinates (four binary positions) giving U=H×{00,11}², with pair graph Γ_H □ Q₂. Interpret the pair coordinates as address bits. For each J⊆H, select all points at address 00 and precisely J at address 01. The selected pair graph is connected, and each selected vertex has an unselected neighbor obtained by changing the first address bit. The cut lift creates 2^|H| distinct minimal forts in dimension m+5, decoded from the layer-zero points.

This proves the lower bound for odd d with m=d−5. For even d, use the preceding odd dimension and take F×V(Q₁). It is a fort. Any subfort has each nonempty slice a fort in the original cube: outside F vertical neighbors are unselected; within F horizontal neighbors are unselected because F is independent. Minimality forces each nonempty slice to be all F, and an absent other slice gives a singleton vertical neighbor. Thus the product is minimal. Now m≥d−6 and |H|≥2^(d−O((log d)²))=N^(1−o(1)). The trivial upper bound 2^N gives the double-log limit.

## 2. Upper bound: component deletion and entropy

Let F be a minimal fort in a finite simple d-regular graph, d≥1. Form Γ on F by connecting pairs of F-neighbors of every outside vertex of degree two into F. For each connected component C_i of size c_i, a spanning tree uses c_i−1 distinct outside witnesses. Different components use disjoint witnesses.

If C_i≠F, then F∖C_i is a nonempty nonfort. Some vertex u outside that set has exactly one neighbor in it. If u∈C_i, then deg_F(u)≤c_i. Otherwise u∉F and r=deg_F(u)≥2; equality would give an edge of Γ between C_i and another component, impossible. Thus r≥3, with r−1 neighbors in C_i and r≤c_i+1. Such an outside witness serves at most one component because r−1>r/2. These outside witnesses are distinct from degree-two spanning-tree witnesses; inside witnesses are disjoint as well.

For an integer B≥1, let L={u: deg_F(u)≤B+1}. Count the spanning-tree witnesses and a further witness for each proper component of size at most B. There are at most |F|/(B+1) larger components and at most one improper component. Thus

|L| ≥ |F| − |F|/(B+1) − 1, and |F| ≤ a(|L|+1), where a=(B+1)/B.

Let X be a uniformly random minimal fort. By the entropy chain rule and the fact that each vertex belongs to d open neighborhoods, Shearer's inequality gives dH(X) ≤ Σ_u H(X restricted to N(u)), with entropies measured in bits.

Fix z∈(0,1) satisfying z^a(1+z)=1. For a local subset S of a neighborhood assign weight z^(|S|−ad·1_{|S|≤B+1}). The normalizing partition function is bounded by

Z ≤ (1+z)^d + z^(−ad) S_B = (1+z)^d(1+S_B),

where S_B=Σ_(j=0)^min(d,B+1) binom(d,j)z^j.

Nonnegative relative entropy against the normalized law gives H(local)≤log₂ Z − log₂ z · E[|S|−ad·1_{|S|≤B+1}]. The sum of expected scores is at most ad by the deletion inequality. Divide the summed entropy inequality by d to get

**log₂ M(G) ≤ N log₂(1+z) + (N/d)log₂(1+S_B) − a log₂ z.**

Choose B=floor(√d). Then a→1, z→φ^(−1), and log₂(1+S_B)=O(√d log d)=o(d). The stated upper bound follows.

## 3. Reproduction and limits

Run `node verify.mjs` (no packages required). The finite checker directly enumerates Q1–Q4, counts respectively 1, 2, 14, 348 minimal forts, and checks the deletion inequality for all 5,690 pairs of minimal fort and integer B from 1 through N. A separate direct zero-forcing replay constructs 16 cut-lift sets in Q9 from simple paired-bit seeds, checks the fort condition, and performs 416 deletion tests. These are finite controls, not enumeration-based proofs of the infinite results above.

```json
{
  "deletionLemma": [
    {
      "d": 1,
      "minimal": 1,
      "forts": 1,
      "checks": 2
    },
    {
      "d": 2,
      "minimal": 2,
      "forts": 7,
      "checks": 8
    },
    {
      "d": 3,
      "minimal": 14,
      "forts": 93,
      "checks": 112
    },
    {
      "d": 4,
      "minimal": 348,
      "forts": 17487,
      "checks": 5568
    }
  ],
  "cutLift": {
    "d": 9,
    "subsets": 16,
    "sizes": [
      20,
      25,
      25,
      26,
      25,
      26,
      30,
      27,
      25,
      30,
      26,
      27,
      26,
      27,
      27,
      24
    ],
    "deletionChecks": 416
  }
}
```

## References and attribution

1. Brimkov, Cameron and Grubbs, *On the forts and related parameters of the hypercube graph*, [arXiv:2507.10826v1](https://arxiv.org/html/2507.10826v1). Section 6 formulates the minimal-fort counting/classification question; Section 5 gives prior Cartesian-product constructions.
2. D. S. Krotov, *The extended 1-perfect trades in small hypercubes*, [arXiv:1512.03421](https://arxiv.org/abs/1512.03421), §3 Corollary 2 and §7. Primary trade existence is credited to the cited Solov'eva work; we use the stated existence result, not a new coding theorem.
3. Becker et al., *On the number of minimal forts of a graph*, [arXiv:2404.05963](https://arxiv.org/abs/2404.05963), including the strict Sperner improvement in §3.
4. A. Abiad and S. Ghasemi Nezhad, *Fort Abundance in Zero Forcing*, [arXiv:2609.11754v1](https://arxiv.org/html/2609.11754v1). Its arbitrary-fort and inclusion-minimal-fort count results are distinct.
5. The entropy proof uses classical Shearer and Gibbs/relative-entropy arguments (compare Kahn, *An entropy approach to the hard-core model on bipartite graphs*, [DOI:10.1017/S0963548301004631](https://doi.org/10.1017/S0963548301004631)).

These original proofs and checker are offered as reproducible research evidence. No historical priority, peer-reviewed acceptance, exact count, or AI causal superiority is claimed.
