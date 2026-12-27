# Frozen paths in an optimal flow: exact one-interval versus two-interval complexity

## Model and theorem

An undirected capacitated graph has an optimal old receipt made of unit simple s–t paths with distinct identifiers. After a capacity change, maximize the old identifier weight retained *unchanged*, while permitting new paths to complete a new maximum flow. Insertion costs are separate. For retained paths R define u_e as the total **absolute** usage of edge e; let M' denote the new maximum flow.

A retained set is extendible exactly when c'−u is nonnegative and its maximum flow is at least M'−|R|. Equivalently, every s–t cut X must have
[
\sum_{P\in R}(|P\cap\delta X|-1)\le c'(\delta X)-M'.
]
This follows by reserving the paths and applying max-flow/min-cut to the remaining capacities; a signed reverse residual must not cancel an unchanged path.

For a complete nested chain of cut constraints, half the extra crossings is the count of backward passages across that boundary. If each path contributes a 0–1 consecutive interval, the retained weighted maximum is an integral linear program with cut capacities floor(slack/2). Interval columns have the consecutive-ones property and are totally unimodular (alternating signs on any subset of ordered rows establish the criterion). Include edge-capacity constraints or verify they hold jointly; the chain must account for all cuts. This is a polynomial-time guarantee for this specific model.

Two intervals per path already make the exact problem NP-hard, even altering just one shared edge. Reduce from split-interval maximum independent set, known hard by Bar-Yehuda et al., [Scheduling Split Intervals](https://doi.org/10.1137/S0097539703437843). For n jobs represented by at most two disjoint integer cell intervals, compress ordered endpoints to K cells. Write C=6n, M=C−2, B=M+1−n. Hubs H0,…,HK=t. Use s–z of capacity M+1 and z–H0 of capacity M. Each job receives a simple path using fresh rail vertices for every layer visit. Start at layer0, ascend to b for each component [a,b], jump back from b to a−1, then ascend again and continue to K. Rail edges have capacity1; every rail vertex is attached to its own layer hub with capacity C+1. Enter and exit using endpoint spokes. Thus each path has at most two backwards edges. At boundary j with d_j jobs covering that cell, insert a hub pad edge capacity C−n−2d_j≥3n. Add B physically disjoint two-edge unit bypass legs z–b_i–q and one shared q–t capacity B. The n+B old paths saturate s–z and are optimal. Removing just q–t invalidates the B bypass identifiers; the new optimum is M.

For retained rail set R, r=|R|, a cut separating a rail vertex from its hub has residual at least C. Cuts separating gates have residual at least M−r. A nonprefix arrangement of hubs crosses at least three pad edges, total at least9n>M. Otherwise the hub prefix at cell j has residual C−r−2d_R(j), and the bypass legs cannot lower it. It meets M−r iff d_R(j)≤1. Thus the retained paths extend to the new optimum iff the selected split intervals are mutually disjoint. The empty selection proves the new maxflow M, and capacity constraints never independently eliminate a rail subset. The graph uses O(nK)=O(n²) vertices/edges after compression, integral O(n) capacities, and distinct simple path identifiers. This is an exact reduction, not an approximation-preserving claim for the number of modified records.

## Direct control

A separate four-job example in five cells used interval lists {[1,2],[4,4]}, {[2,3]}, {[4,5]}, {[1,1],[5,5]}; 67 vertices and120 edges, old optimum23, new optimum22. Independent exact Edmonds–Karp residual maxflows across all16 subsets agreed with the disjointness test. Maximum retained count2, attainable by masks6 and10. The construction above specifies the actual instance and makes every check reproducible. These are mathematical synthetic examples, not measurements from a deployed system.

Credit: the split-interval hardness result is prior, as are max-flow/min-cut and total unimodularity. The scoped path-retention reduction and controls are presented without historical priority, measured speed or causality claims.
