# Exact shared-identity condition for protected repairs

Suppose U,V are finite contexts, W=U∩V, and a fixed function partitions physical points into fibres by output y. Local minimum deletion repairs retain one representative per nonempty fibre. A protected physical point must be retained. Let Q_U(y) and Q_V(y) be the allowed representatives: all when there is no protected point, the protected one when there is exactly one, empty when the protection is infeasible.

For a fibre present in both contexts, agreement of the two local repairs on shared physical points has exactly
`|Q_U∩Q_V∩W| + |Q_U\\W| |Q_V\\W|`
choices. Either both select the same shared point or both select outside W. The second case cannot give global injection on this combined fibre. For a fibre appearing in only one context, retain the number of allowed representatives in that context. For k contexts, each physical point has an incidence mask of contexts containing it. A candidate is allowable only if it is available in every such context; compatible representatives are exact covers of the nonempty context indices by disjoint incidence masks. Product over independent fibres gives total compatibility count.

Example using [Peter Norvig's original solved Sudoku example and C2 units](https://www.norvig.com/sudoku.html): take U as row C plus column 2 and V as row C plus the upper-left box. These are constructed deletion/retention questions on authentic solved-grid geometry, not Sudoku solving. Independent enumeration of 256×64 minimum local repairs gives 64 shared-consistent and just four globally injective pairs; with U's C5 protected, 128×64 give 32 consistent and four globally injective; adding V's B3 to that protection gives zero consistent pairs. Protecting U's D2 and V's B3 gives 32 consistent but zero globally injective pairs. The 21-point union needs 12 deletions for one representative per digit; there are 1,296 minimum repairs on the union itself.

Standard fibre grouping and exact-cover reasoning are credited; the explicit physical-identity boundary is the worked result. No Sudoku speed claim, causal advantage, or historical firstness claim.
