# Exact finite-context quotient beyond Pareto pruning

The public [OR-Library GAP source](https://people.brunel.ac.uk/~mastjjb/jeb/orlib/files/gap1.txt), instance c515-5, supplies the resource entries in this small induced example. This is not the original full optimization problem.

Two available agents, capacity (40,38), three jobs: resource matrix rows (16,20,9) and (12,22,18). With the third job assigned to agent 1 or 2, the first two jobs have residual capacity contexts (31,38) and (40,20).

| Routes for first two jobs | Usage | Feasibility bits |
|---|---|---|
| 1,1 | (36,0) | 01 |
| 2,1 | (20,12) | 11 |
| 1,2 | (16,22) | 10 |
| 2,2 | (0,34) | 10 |

No usage vector dominates another componentwise. The two fixed contexts nevertheless yield exactly three distinct Boolean response vectors, so three states are necessary and sufficient for this labeled finite query menu. A new context (16,22) separates the merged pair. Direct enumeration of all eight assignments gives five feasible ones; retaining one representative per class gives four unless multiplicity is carried (1,1,2). Scope: Boolean feasibility and this context set, not arbitrary future contexts, profit or individual identity. Equivalence by response vector is classical; no new general algorithmic or speed claim.
