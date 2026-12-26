# Stationary visit-count identification: a linear obstruction
For d≥6 put L=⌊(d−4)/2⌋, M=⌈(d−4)/2⌉. Construct two irreducible lazy rational doubly stochastic matrices P,P′ on d states. Under uniform stationary start, the full law of the vector of state visit counts in N visits is identical for N≤⌊d/2⌋, but principal minors of I−P and P differ.

## Construction
Take triangles A=(0,1,2), B=(3,4,5). Connect 0 to 3 by an undirected path of L edges, 1 to 4 by an internally disjoint path of M edges. Triangle cyclic forward arcs have integer weight3, reverse weight1; connectors weight2 in both directions. Fill diagonals to row sum16. Balanced cycles and symmetric connectors give column sum16. P=W/16, P′=W′/16 where W′ reverses triangle A weights alone. Both have uniform stationary law, reciprocal connected support and diagonal≥10/16.

## Equality
A path using a nonloop edge from both triangles needs at least L+2 transitions, L+3 visits. For N≤L+2=⌊d/2⌋, reverse each trajectory using a nonloop A edge, leaving all others unchanged. This is an involution preserving counts. Since A paths cannot contain B edges, reversal matches every weight under W′; other paths also match. Uniform initial state proves full count-law equality.

## Principal minor and next horizon
Delete states 2 and 5; remaining off-diagonal support is a chordless cycle of length d−2. In det(16I−W) on these vertices only fixed points, disjoint edge transpositions and two full oriented cycles contribute. Fixed points and pair-products unchanged. Cycle products total 6·2^(L+M) before reversal and 10·2^(L+M) after, both with negative determinant signs. Thus determinant difference is 4·2^(L+M)>0; scaling gives distinct principal minors of I−P, and the same nonzero cycle change holds for P. At N=L+3 select vertices of a shortest connector and 0,1,3,4 once each. Except d6, the induced path has two Hamilton traversals with weight totals 6·2^L vs 10·2^L; d6 has eight traversals and totals56 vs72. Divide by d·16^(N−1) for probabilities.

## Replay
Enumerate supported N-visit trajectories with integer W transition products and group by occupancy vector; independently compute deleted principal determinants by fraction-free elimination. Recorded d6..18 controls agree. Independent d19 has L7,M8, N9 with 6,912 nonzero vectors and equality, principal determinant difference131,072; at N10 totals768 vs1280. Global transpose preserves the law at all N by full reversal (negative control).

## Context
[Pemmasani §5](https://arxiv.org/html/2611.14587v1#S5) asks the discrete question; main occupation-time results address continuous time. Classical stationary reversal: [Aldous–Fill Ch.2](https://www.stat.berkeley.edu/~aldous/RWG/Book_Ralph/Ch2.S2.html). Only a necessary uniform discrete lower bound, not sufficiency, exact threshold, priority or external peer review.
