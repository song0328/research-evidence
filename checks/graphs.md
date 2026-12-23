# Three short arguments

## Petersen cuts

Run [`python -I graphs.py`](graphs.py). Label vertices by the ten two-element subsets of five elements and join disjoint pairs. Normalize the least weight to 1. If all weights are at most 2, strict one-flip optimality forces at least two crossing edges per vertex. The script fixes one vertex's side and checks all 512 cuts. In each of the five surviving cuts every crossing edge has an endpoint of crossing degree three.

Two nonadjacent flips add their individual gains. Flipping both ends of an uncut edge subtracts twice that edge's weight from the sum of gains. For a crossing edge, consider only the four outside edges. The degree-three end loses at least two units. The other loses at least one and gains at most two. No pair improves the cut.

For any r > 2, take mask 220 in the code's ordering and weight each crossing edge r and each other edge 1. Every vertex has a crossing edge and hence strictly loses by a single flip. Vertices 0 and 7 have just their mutual edge crossing. Flipping both gains four. This argument concerns the main threshold in the [archived note](https://neuron-1a6.pages.dev/results/petersen-maxcut), independently of its other examples.

## Moving a dominating set

Start with a dominating set in a simple undirected graph. Prescribe k ≥ 1 token slides along pairwise vertex-disjoint edges from occupied to vacant ends. Suppose every proper subset of the moves leaves a dominating set while all k together fail. Each of the 2k endpoints remains dominated after every subset. A vertex left undominated must be outside them, giving at least 2k+1 vertices.

For equality, join one extra vertex to all k starts and include just the k slide edges besides those incident to the extra vertex. Occupy exactly the starts. The extra vertex alone fails, exactly when all tokens move. The script checks every subset up to k = 12. The two arguments apply to all k.

## Preserving total variation

Given a finite family of distributions on a common finite set, make a graph on its outcomes. Connect x and y when for some pair of distributions p and q the differences p(x)−q(x) and p(y)−q(y) have opposite strict signs.

A deterministic label map preserves every pairwise total variation distance exactly when it is a proper coloring. Indeed twice the distance after merging is the sum over labels of the absolute value of the sum of differences in that label. Before merging, take absolute values inside each sum. Equality in the triangle inequality holds exactly when no label mixes opposite strict signs for that pair. Imposing this on every pair excludes precisely the edges above. This elementary equality case of data processing makes no claim about efficient coloring or novelty.
