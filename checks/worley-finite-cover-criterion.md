# Finite cover degree in a finite-difference ideal lattice

## Statement
Let P be a set-sized poset, I an ideal, and L all ideals differing from I by finitely many points. Write p(x) for the number of strict predecessors outside I if x is outside I, or the number of strict successors inside I if x is inside I (possibly infinite). Let A_n be the points with p(x)≤n.

The following are equivalent: every ideal in L has finite upward and downward cover degree; each A_n is finite; every finite-radius Hasse ball centered at I is finite. Equivalently, each fixed finite strict predecessor-set fibre outside I and each fixed finite successor-set fibre inside I is finite. For N=|A_(r−1)| finite, 
`1+N ≤ |B(I,r)| ≤ sum_{j=0}^{min(r,N)} binom(N,j)`.
Take A_(−1) empty.

## Proof
Worley's established component and single-point cover framework is credited below. Between distinct comparable ideals with finite difference, a minimal point in the larger difference can be added to the smaller ideal. Hence covers change exactly one point. Deleting maximal points of J\\K and inserting minimal points of K\\J gives a shortest Hasse path of length |J△K|.

Changing an outside point x requires inserting x and every external predecessor; the ideal I∪↓x attains this minimum of p(x)+1. The dual construction removes x and its internal successors. Infinite p prevents any finite change. A point with p(x)≤r−1 gives a distinct ideal in the ball, identified by its unique maximal newly added (respectively minimal removed) point. In the converse direction, every changed point of a radius-r ideal is in A_(r−1); at most r points change and the changed set determines the ideal. The displayed bounds follow. Finite degrees and finite balls are equivalent by connectedness and induction over radius. Finite fixed predecessor-set fibres imply finite levels by induction on n, since each predecessor of a point of level at most n lies in an earlier level; the reverse is immediate. The successor statement is dual.

For uniform bounds, let R contain the reachable points p(x)<∞. Any upward or downward frontier is an antichain in R. Given any finite antichain A⊂R, the ideal J=(I\\↑A)∪(↓A\\A) differs finitely from I, excludes A, and contains all strict predecessors of A. Its upward cover degree is at least |A| and J∪A has downward degree at least |A|. Thus both suprema equal the supremum of finite antichain cardinalities in R. Pointwise finite degree need not imply a uniform bound.

## Evidence and prior
[Dale R. Worley, arXiv:2603.05841v3](https://arxiv.org/html/2603.05841v3), Definitions 4.1, Lemmas 4.3–4.8, §5.2, §8, develops the finite-difference representation and raises the finite-cover question. [Notebook Problem 51](https://theworld.com/~worley/Math/problem-notebook.pdf#page=5) asks for the underlying-poset conditions. The [earlier paper, Remark 3.6 and Fig. 4](https://theworld.com/~worley/Math/k-row-pub.pdf#page=6) already supplies a related finitary counterexample; we do not claim that example or the original representation framework. Historical priority of the exact criterion remains unconfirmed.

Independent finite verification enumerated 5,232 naturally labeled transitive relations on n≤6, 101,659 reference ideals, and checked shortest paths by literal inclusion covers and BFS. There were 2,174,863 ordered distances, 705,911 ball bounds, 604,252 minimum-toggle comparisons and 5,232 width-degree comparisons. All matched the original looser ball inequality (upper bound 2^N); the radius-specific sharpening follows directly from Hamming distance. This is a scoped characterization, not a new general Birkhoff representation or a proof of priority.
