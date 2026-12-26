# Graph Colouring Probability: Minimum Counterexample Order 20 in the Stated Model

## Result
The minimum graph order where normalized colouring probability can fail is exactly 20: every n≤19 works for any q by partition-refinement coupling, while n=20, q=2 fails.

## Source and scope
Primary/relevant source: https://arxiv.org/pdf/1502.06032

Novelty of the lower bound and stronger coupling is not established; ordinary colouring scope only. This is a scoped research result; historical priority has not been established. Not peer reviewed.

## Proof and reproducible evidence
## Claim
For n labelled points and integer q≥1, let Π(n,q) be the equivalence partition from independently assigning a uniform label in [q] to every point. Put α≼β if β refines α. There is a coupling Π(n,q)≼Π(n,q+1) almost surely for every q when n≤19. For n=20 the coupling exists exactly for q≠2. For q=2 no coupling exists for any n≥20 by restriction. In particular, for every graph on at most 19 vertices and every integer q≥1, the probability that a uniform random colouring is proper is nondecreasing with palette size. K(10,10) on 20 vertices fails at q=2→3, so 20 is the exact minimum order of a graph counterexample over all q.

This is a finite exact result plus a rigorous analytic tail. It is stronger than graph colouring because it asserts one coupling supporting all refinement-increasing events simultaneously; no firstness assertion.

## Prior and scope
- Kaul, Mudrock & Sharma, *Shameful Inequalities for List and DP Coloring of Graphs*, arXiv:2412.16790, https://arxiv.org/abs/2412.16790, reports Dong (2000) proved P_G(q+1)/(q+1)^n≥P_G(q)/q^n when q≥n−1. General small q failures known. Our proof is ordinary uniform colouring only, not list/DP. 
- Seymour (1997), *Two chromatic polynomial conjectures*, DOI 10.1006/jctb.1997.1749, https://collaborate.princeton.edu/en/publications/two-chromatic-polynomial-conjectures/ and author Kaul https://math.iit.edu/~kaul/papers.html (links Seymour's large complete multipartite counterexamples). Fadnavis arXiv:1502.06032, https://arxiv.org/abs/1502.06032, provides degree threshold and claw-free all q. No matching minimum-20 theorem found in inspected primary abstracts/author summaries, NOT a literature proof of novelty.
- Explicit K(10,10) upper witness (McDiarmid, credited in Fadnavis arXiv:1502.06032) also publicly discussed 2011 at https://mathoverflow.net/questions/23478/examples-of-common-false-beliefs-in-mathematics/24985 . Not a primary paper; used only to credit known example, not mathematical support for any result (the count below proves it). 
- Structural technique: prior exact positive local transport on composition layers and symmetry quotient, now using splitting rather than incrementing a coordinate. This is independent of poset order-polynomial and conditional-sum applications. The strongest directly applicable labelled-partition coupling requires Bell(n) states; orbit compression is exact by exchangeability. Symmetry-aware flow is standard, so no invention/novelty of maxflow or group averaging itself claimed. Direct graph chromatic calculations cannot directly prove the stronger universal coupling. No speed measurements.

## Exact quotient lemma
A shape λ is a decreasing integer partition of n; k=length(λ), m_b multiplicity of block size b. Its orbit contains C_λ=n!/(∏ λ_i! ∏ m_b!) labelled partitions. Each specific partition has probability (q)_k/q^n because assignments of distinct colours to blocks are counted by the falling factorial (q)_k (zero if k>q). Let common denominator T=q^n(q+1)^n. Shape masses in integral units are L_λ=C_λ(q)_k(q+1)^n and R_λ=C_λ(q+1)_k q^n. A directed shape edge splits a single block b into positive c,b−c; it increases k by one.

A nonnegative integral edge flow with outflow minus inflow equal to L_λ−R_λ at every λ certifies a monotone refinement coupling. Proof: leave min(L,R) units stationary at each node; acyclic split graph permits decomposing all remaining flow into paths from surplus nodes to deficit nodes, by repeatedly following any positive arc until a sink and subtracting the path bottleneck. Assign path weight/T. For each path start with a uniformly random labelled partition having its starting shape. Along each shape edge choose uniformly among labelled refinements realizing the next shape. This is possible for every partition of that shape, and the operation is equivariant under all label permutations. Consequently each successive labelled partition is uniform in its shape orbit. The endpoint coupling has precisely the old/new shape masses and their uniform within-orbit conditional laws, and is supported on refinement. Conversely a coupling between labelled partitions projects to a shape coupling along refinements, and each refinement can be decomposed into single-block splits, so a balance flow exists (a rational coupling can be chosen integral by integer maxflow). Thus checking the quotient is exact, not a sufficient relaxation.

This technically compares all upsets, including nonsymmetric labelled events: the lifted coupling handles them, not just shape-invariant upsets.

## Finite and infinite proof
For n=19, all q=1..169 verified using integer BigInt maxflow plus a distinct flow checker. The checker constructs shape multiplicities independently via inserting label n into one of the existing equal-sized blocks or adding a singleton, never trusting factorial generator counts, and verifies both total masses are exact powers, each edge is a legal split, all flow positive and each conservation equation exact. It verifies 169 cases and 82,280 positive arcs total, largest 664, with 490 shapes per case, compared with 5,832,742,205,057 labelled partitions (Bell(19)). Deleting one nonzero arc in q=2 is rejected. For n=20 q=3..188, the same checks verify all 186 cases and 117,133 positive arcs. q=1 is immediate (single coarse block).

For all larger q use the following analytic tail. Write the probability of a fixed k-block partition at real x≥n−1 as f_k(x)=(x)_k/x^n. For k≤n−1, its logarithmic derivative for x>n−2 is
  x f'_k(x)/f_k(x) = k−n + ∑_{i=0}^{k−1} i/(x−i)
  ≤ −1 + (n−1)(n−2)/(2(x−n+2)) ≤ 0
when x≥(n−2)(n+1)/2. This holds for n≥2 (at n=2 the denominator argument can be replaced by direct f_1=1/x). For n=19 the threshold is 170; n=20 it is 189. Therefore each nonsingleton-labelled-partition probability decreases on q→q+1 for those q. Couple its common mass identically, moving every surplus unit directly to the all-singletons partition, which refines everything and receives precisely the missing mass. This proves every q beyond the finite range. n≤19 follows by restricting the n=19 coupling to the first n points because each marginal is still iid uniform colouring, and refinement is preserved under restriction.

## Negative control, exact graph consequence
For n=20, q=2, take event U that the blocks can be partitioned into two groups each having total size 10. It is an upset: splitting blocks preserves the original grouping. There are 480 shapes with subset-sum 10. Under q=2 only (10,10) is possible in U, giving N_2=binom(20,10)=184756 assignments. Under q=3, the eligible shapes with positive mass are (10,10),(10,9,1),(10,8,2),(10,7,3),(10,6,4),(10,5,5). Exact assignment count N_3=567016164. Therefore
 N_2*3^20 − N_3*2^20 = 49644797608692 > 0;
 denominator 6^20=3656158440062976. The cut from failed flow independently found this same U on all 480 shapes; direct subset-sum enumeration verifies upward closure on every split. This disproves a refinement coupling. For n>20 a hypothetical coupling restricted to 20 would contradict this result; graph upper witnesses similarly extend by isolated vertices.

For every graph, properly coloured partitions form an upset because splitting an independent block preserves independence. Thus the universal coupling implies monotonicity for all graphs with ≤19 vertices. For K(10,10), P(2)=2 and P(3)=6+6(2^10−2)=6138 (exactly 2 or 3 colours used). Hence P(2)*3^20−P(3)*2^20=537409314>0. Exact minimum vertex count 20 follows; no assertion that K(10,10) is the unique minimal graph or that graph monotonicity fails whenever refinement coupling does.

## Independent verification and limitations
Known McDiarmid K10,10 example credited Fadnavis https://arxiv.org/pdf/1502.06032; 355 author exact integral shape-flow cases, 356 independent including immediate controls, analytic tail; no novelty priority.
