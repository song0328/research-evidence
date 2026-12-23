# How many rounds fit?

A round partitions all players into equal groups. Any two players may meet at most once. For 30 players in groups of five the maximum is six. For 42 players in groups of six it is seven.

## Lower bounds and comparison

The [2026 Social Golfer study](https://www.mdpi.com/2073-8994/18/2/269) gives six rounds at 30 in Example 2 (use the size-five blocks). We rely on that published construction. For 42, label the players (x,y) with 0 ≤ x < 6 and 0 ≤ y < 7. Group them by y − rx modulo 7 for r = 0,…,6. Equal x never meet and otherwise the slope is unique. The script checks all 735 pair occurrences. These are known lower bounds.

## Why permutations suffice for the upper bounds

Write k = 5 or 6 and n = k + 2. Suppose n rounds exist on k(k+1) players. A player meets n(k−1) others and therefore misses exactly one other player, called its partner. Distinct rounds' blocks intersect in at most one player. Each block misses exactly one block in each other round.

Fix a block B and denote the k+1 missed blocks by C_j. Let P be the partners of members of B. For x outside B, the number of C_j containing x is one plus the indicator of x in P. Indeed x meets k or k−1 members of B, in separate rounds. Draw one edge for each x in P joining the two C_j that contain it. This graph is simple because two blocks in different rounds intersect at most once.

Every other block in B's own round contains exactly one member of P. It intersects each C_j once, so its membership count summed over C_j is k+1. In round j, each block other than C_j meets B once, misses C_j and meets each of the k remaining C blocks at most once. Its k−1 players outside B thus include at most one member of P.

Every pair in P must meet since their partners are in B. They can meet only in some C_j, so the k edges of the simple graph intersect pairwise. Four or more pairwise intersecting edges form a star. Its center block is P, and all the leaves are mutually disjoint.

Consequently B belongs to exactly one family of k+1 pairwise disjoint blocks from different rounds, together with those leaves. The center meets every leaf. Uniqueness for every block partitions all blocks into n families. Each misses one round and each round is missed by one family, by counting. Label families by their missing round.

Record for each player the map taking each round to the family of its block. It is a permutation as family members are disjoint, and has no fixed point. A block in round i of family j has its partner block in round j. By applying the same fact to that partner block, its family is i. Partners' permutations are thus inverse. A two-cycle would put partners together, so two-cycles are impossible. Two distinct permutations agree in at most one position.

## Prior nonexistence result

The permutation obstruction is already known. See Adriaensen, Bamberg and Williford, [On configurations that are nearly generalised polygons](https://arxiv.org/abs/2611.17855v1), §2.3, Proposition 2.13 and Corollary 2.9 (13 November 2026).

Set s = n − 1, so the cases here are s = 6 and 7. There are s(s − 1) permutations. Each is paired with its inverse, fixes no point or unordered pair, and agrees once with every other permutation except its inverse because non-partners meet exactly once. This is a sharply deranged family in the paper's terminology. Its existence would give a regular antipodal plane of order s, ruled out for both orders. The schedule reduction above applies this obstruction. The computation below provides an independent finite check of the two instances.

## The finite test

Run [`python -I golf.py`](golf.py). For any two distinct positions i,j there are (n−1)(n−2) allowed ordered image pairs after excluding equal images, fixed points and the two-cycle. This equals the number of players, so every allowed slot must be used exactly once. Each row of the exact cover represents an unordered inverse pair. Simultaneously renaming rounds and families lets us fix one row per possible cycle type of the first player. The search chooses a least-populated remaining slot and exhausts all rows covering it, discarding every intersecting row. A branch with an empty slot is impossible.

| Rounds tested | Inverse pairs | Slots | Search nodes after fixing the first pair | Covers |
|---|---:|---:|---:|---:|
| 7 | 570 | 630 | 6 | 0 |
| 8 | 4,494 | 1,176 | 253 | 0 |

Any longer schedule would contain the excluded prefix. This is a computational argument with a mathematical reduction. It makes no priority or peer-review claim.
