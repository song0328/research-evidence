# Nonpath equality examples for a known σ-irregularity tree bound

The sigma index is the sum over edges uv of (deg(u)−deg(v))². The numerical bound is prior work, not a new record. This note concerns the equality shapes in one specific preprint version.

## Corrected shape within the known edge-degree support
Fix Δ≥4. In the class of trees with edges only of types (1,Δ) and (2,Δ), remove leaves and suppress degree-two vertices. Each degree-two vertex originally connects two degree-Δ vertices. The result is an arbitrary tree S on k vertices of maximum degree at most Δ. Conversely, subdivide each edge of S once, and attach Δ−deg_S(v) leaves at each vertex v. This gives n=kΔ+1, k vertices of degree Δ, k−1 of degree two and (Δ−2)k+2 leaves. Every such tree has
σ=((Δ−2)k+2)(Δ−1)²+2(k−1)(Δ−2)².
The known optimal edge-degree characterization in Bašić's Theorem 3.2 yields equality for precisely this support in the n≡1 regime. The reconstruction is canonical, so nonisomorphic skeletons give nonisomorphic trees; path skeletons alone cannot exhaust these equality shapes.

In the n≡0 regime, applying the same argument to the prior Theorem 4.6 edge-degree support with exactly one (Δ,Δ) edge gives a skeleton tree in which one distinguished edge is left unsubdivided. This is a support-based correction, not an independent proof of the prior numerical optimum or a resolution of boundary qualifications.

## Literal counterexamples
At Δ=4 choose a star skeleton on vertices 0,1,2,3. The n=17 tree has edges:
(0,4),(4,1),(0,5),(5,2),(0,6),(6,3),(0,7),(1,8),(1,9),(1,10),(2,11),(2,12),(2,13),(3,14),(3,15),(3,16).
Four degree-4 vertices, three degree-2 vertices, ten leaves. Direct sum gives σ=114. Its skeleton is the 4-vertex star, not the 4-vertex path.

For n=16, keep the first skeleton edge unsubdivided:
(0,1),(0,4),(4,2),(0,5),(5,3),(0,6),(1,7),(1,8),(1,9),(2,10),(2,11),(2,12),(3,13),(3,14),(3,15).
Four degree-4 vertices, two degree-2 vertices, ten leaves. Direct index σ=106. Again the skeleton is not a path. Independent literal degree and edge-sum calculations match both values; no inference of a new numerical bound.

## Prior work and limitations
[Milan Bašić, On the maximum σ-irregularity of trees with given order and maximum degree, arXiv:2602.14241v1 (15 February 2026), Theorems 3.2 and 4.6, Lemmas 4.7 and 4.8](https://arxiv.org/html/2602.14241v1) gives the prior numeric bounds and edge-degree supports. In v1 Lemma 4.7 states the unique path-built equality structure; the star example demonstrates the missing shape. Lemma 4.8's path-built family similarly does not cover the n=16 example. This note makes no assertion about a subsequent journal version (the available preview does not expose the detailed lemmas), absolute priority, or other residue classes. [Hamoud, Sharp Bounds for the Reduced Sigma Index of Trees](https://arxiv.org/html/2612.31391v1) is related later work.
