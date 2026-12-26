# Linear-time graph consistency from connected triples
Given explicit n-vertex labeled set V and list T of three-element subsets, find graph whose connected induced triples are exactly T or reject; connected witness optional. [Bastide et al. §3 Lemma1, §7](https://jeffe.cs.illinois.edu/pubs/pdf/triples.pdf) give O(n|T|) consistency and ask for linear/expected linear time. The original 2-SAT clauses and potential edges are prior.

## Local characterization
For n≥3 every edge of a connected graph extends to a connected triple. Let P be shadow pairs occurring in T, assign Boolean x_uv to each. In disconnected realization an edge outside P is isolated K2 component edge; delete harmlessly. Connected witness requires P connected, sufficient whenever realization exists since each P edge connected by path in its listed triple. Handle n<3 directly, empty T with n≥3 gives isolated graph for unrestricted existence.
For each v link L_v on A_v={u:vu∈P}, edge uw iff vuw∈T. Actual selected neighbors must be clique (two selected edges force listed triple), complement independent (two absent force missing triple). Conversely every local split partition with shared edge variables yields exactly T: all three local pair-positive clauses for listed triples imply ≥2 edges; missing triples pair-negative constraints imply ≤1 edge, with nonshadow variables false.

## Compact encoding
Find one split partition C,I of L_v by descending degree d_i (bucket sort), k=max{i:d_i≥i−1}. If split, take maximal clique split partition (move at most one I vertex adjacent to all C), clique degrees≥k−1 and I≤k−1; ties preserve first-k degree sum. Identity sum_C d−sum_I d=2e(C)−2e(I)=k(k−1) iff C complete,I independent; reject on failure. Empty link direct.
Let z_u=x_vu.
(1) For each link edge uw add z_u∨z_w. At most one C vertex can be excluded.
(2) For I enforce at most one selected via prefix auxiliaries s_i for i<r: ¬z_i∨s_i (i<r), ¬s_(i−1)∨s_i (1<i<r), ¬z_i∨¬s_(i−1) (1<i≤r). Prefix OR extends every legal assignment.
(3) For u∈I, h=|C|−deg(u): if h0 nothing; h1 unique missing w∈C add ¬z_u∨¬z_w; h≥2 add ¬z_u since selecting u excludes ≥2 C. This exactly accounts for omitted nonedge constraints. Share each x_uv across its two links; implication SCC decides and returns selected P edges.

## Complexity
Σ|E(L_v)|=3t, Σ|A_v|=2|P|≤6t. Normalize integer labels 1..n; dedup triples and build global pair IDs/local adjacency by constant-pass radix/counting sorts O(n+t). Local degree buckets only |A_v|, not n per link. Find unique missing clique neighbor by XOR of C labels XOR actual adjacency; all neighbors of I in C. No dense complement scan. ≤27t clauses, ≤9t variables, linear SCC. Hence O(n+t) time/space and O(t) if V union of triples. Sparse hashing only expected bound.
Credit [Hammer–Simeone](https://doi.org/10.1007/BF02579333), [Sinz](https://www.carstensinz.de/papers/CP-2005.pdf), [Aspvall–Plass–Tarjan](https://doi.org/10.1016/0020-0190(79)90002-4). Distinct from [Qi uniqueness](https://arxiv.org/abs/2309.10113) and [Kluk–La–Piecyk enumeration](https://arxiv.org/abs/2407.07500).

## Replay
Enumerate graph masks n3..6; signatures use triple bit iff ≥2 edges. Exhaust T masks n3..5; n6 all realizable signatures and 10,000 deterministic tests. Compact existence compared to signature table, returned witness recomputed. 30,670 tests: n3 2/2,n4 16/16,n5 444 feasible/580 infeasible,n6 19,761 accepted/9867 rejected. Independent 1100 link graphs through size5 (702 split), 33,867 selections compared to full pair clauses, no mismatch; dropping cross guard yields 3457 false positives (L edges01,02,C={0,1},I={2}, select1,2). Generated star n128,t8001: compact 86995 clauses versus full1024128, variables23876, witness checked. The theoretical linear reduction, not a benchmark or uniqueness result; priority and external peer review unconfirmed.
