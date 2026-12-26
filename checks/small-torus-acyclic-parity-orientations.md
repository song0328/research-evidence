# Acyclic parity orientations of small tori

## Scope and prior work

Let $G=C_3\square C_q$, with $q\ge 3$, and let $T$ be the set of vertices required to have odd indegree. For $q\ge4$, an acyclic orientation realizing $T$ exists exactly when $|T|$ is even and at least two vertices are outside $T$. For $q=3$, these conditions are sufficient except when the complement is one complete row or column (six exceptions).

Gravier, Petiteau and Sivignon, [Some polynomial classes for the acyclic orientation with parity constraint problem](https://arxiv.org/html/2603.09475v1), Theorem 1.3, prove the cylinder case and the torus case with both circumferences at least four. Section 6 leaves the small circumference-three case open. We use their cylinder theorem and column-decomposition idea (Lemma 4.15); the remaining strip argument and finite checks are below. Historical priority and peer review are not asserted.

## Necessary conditions and finite bases

All vertices have degree four and the edge count is even, so the number of odd indegrees must be even. Distinct source and sink vertices of an acyclic orientation must both have even indegree.

Enumerate all subsets satisfying those conditions. A state $S$ consists of vertices not yet removed from the end of a topological order. Deleting $v\in S$ is legal exactly when the number of its neighbors in $S$ has the prescribed parity. Reachability of the empty set is equivalent to a realizing total order. Label a column by a three-bit mask of its odd-indegree vertices. Exhaustive checks give:

| q | admissible subsets | exceptions |
|---|---:|---|
| 3 | 247 | 770, 333, 555, 666, 707, 077 |
| 4 | 2047 | none |
| 5 | 16369 | none |
| 6 | 131071 | none |

The six q=3 exceptions are exactly the stated full fibers.

## Inserting a strip

Cut the three matching edges joining adjacent old columns. A word of new column masks is called universal if for each of the 720 ordered arrangements of the six old endpoints there exists an ordering of all strip vertices that respects that arrangement, has the requested masks, and preserves each endpoint's parity contribution from its removed matching edge. The strip graph contains the three parallel lane paths, and one triangle per new column. Old endpoint triangles are not included, as their edges are retained in the old graph.

The following words are universal: 00, 03, 30, 33, 77, 353, 356, 707, 737, 7357. The property is invariant under one common lane permutation and reversal. Each word has even total popcount.

For the finite proof, assign each endpoint odd parity precisely if its former matching partner precedes it. Enumerate orders using a subset state of already placed vertices. A new vertex is legal when its placed-neighbor parity is its assigned bit; an endpoint is legal only if it is next among the six prescribed endpoints. The full subset is reachable in all 7,200 tests. For contrast, the word 3 fails in 96 of 720 orders, including endpoint order (0,1,3,4,2,5) when the left endpoints are 0,1,2 and right endpoints 3,4,5. Thus universal insertion cannot simply be assumed for one column.

Given an old topological order, insert the new vertices at the intervals selected by the strip order relative to the six endpoints. Old vertices retain their relative order, old edges retain their orientations except the removed three, and endpoint contributions are preserved. All edges now follow a single total order.

## Induction for q at least seven

If one column has a mask of popcount one, order its triangle $w_1,w_2,w_3$ with $w_2$ the odd vertex. Put it before the remaining cylinder. The cylinder's prescribed set is the old remaining set with both boundary columns toggled. The set has odd cardinality, matching the cylinder's odd edge count. Source and sink potential sets in the cylinder are distinct because boundary degrees are odd; a missing source occurs only when all vertices are prescribed odd, and a missing sink only when precisely interior vertices are prescribed odd. Unless one of these two exceptional sets occurs the cylinder theorem applies. In either exceptional case put $w_1,w_2$ before the cylinder and $w_3$ after it. This toggles only four boundary vertices instead of six, resolving both exceptional sets. The triangle's final indegree values have parity even, odd, even (the last vertex receives two triangle edges and two cross edges). Concatenation realizes the target.

Otherwise every column mask belongs to {0,3,5,6,7}. If two adjacent masks are 77, remove them and apply induction; the number outside the target is preserved. Otherwise let $s$ count nonfull columns. Since 7's cannot touch, $s\ge\lceil q/2\rceil\ge4$.

* Two adjacent nonfull masks that are equal or include 0 can be removed using 00, 03, 30, 33 up to lane permutation. At least two nonfull columns remain.
* If no such pair exists, a run of three nonfull columns has form 353 or 356 up to permutation. Remove it when $s\ge5$. If $s=4$, then $q=7$ or 8; the separated full columns force each run of nonfull columns to have length at most two.
* In the remaining case a full column exists and every gap between consecutive full columns has length one or two. Delete the block consisting of two full endpoints and their gap: type 707 or 737 for gap one, type 7357 for gap two. (A zero or equal pair would have been removed earlier.) For $q=7$, at least one gap has length one, since all gaps of length two would force divisibility by three. For $q\ge8$ either length is allowed.

Each deletion leaves at least four columns, preserves even target cardinality, and preserves at least two vertices outside it (in the 77 case all outside vertices remain, otherwise at least two nonfull columns remain). By induction the smaller torus has a realizing topological order. Universal strip insertion reconstructs the original torus. This proves the classification.

## Independent finite verification

One exact algorithm for both finite checks uses a Boolean reachability table on subsets, with no solver. For bases, initialize the full subset and traverse legal sink deletions as above. For a strip, initialize the empty subset and use legal source insertions in the prescribed endpoint order. Neighbor parities are computed directly from the raw edge list. Memoize each reached subset for each target/order. The base replay visited 3,364 / 31,264 / 307,461 / 2,997,758 states for q=3,4,5,6 respectively. All ten universal words passed 720/720 orders; single mask 3 passed 624/720. The distinctions between exact finite computation and the mathematical induction are essential.

No claim is made about arbitrary graph classes, a general efficient solver, or comparative runtime.
