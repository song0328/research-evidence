# A unique four-row residual resource guard on an explicit benchmark-derived domain

Source: J. E. Beasley's [OR-Library multidimensional knapsack data](https://people.brunel.ac.uk/~mastjjb/jeb/orlib/files/mknap1.txt), also documenting the nested 20- and 28-item examples. This is a derived 28-item scenario with the listed 20-item capacity vector and target 6120, not the original 28-item problem.

Use items 1–20 as A and 21–28 as B. Fix B to zero-based mask 247 (binary index bit i selects source item 21+i). Its profit 6390 exceeds the target so no profit bound on A is needed. Subtract its resource vector from the adapted capacities. The ten residual capacities are (207,160,35,72,79,104,45,60,47,57).

The inequalities in original rows 2,3,9,10 are equivalent to all ten on this binary A domain. All 2^20 assignments can be tested by nonnegative prefix pruning: split each item into options 0 and 1, abandon a prefix only when one of these four rows exceeds its residual cap, and at each surviving leaf evaluate every original row. An independent replay has 4,269 tree nodes and 996 survivors; every survivor passes all ten rows.

Each of the four rows is mandatory among subsets of the original coordinates. With zero-based mask bit i denoting item i+1, masks 49216, 278561, 16896 and 360576 respectively violate only row 2,3,9 and 10 while satisfying all the others. Any sufficient subset must thus retain each. The four-row guard is unique and minimum in this fixed class.

This cannot be blindly transported to another exterior choice: with B mask 2, the same four inequalities and required residual profit give 340 admissible A masks but only 38 satisfy all ten inequalities. Mask 549152 is a concrete projected candidate violating the then-omitted fourth row by 3; another exterior choice (mask 20) makes it globally feasible again.

General principle: find a hitting set of the nonempty violated-row signatures of the finite domain, and scope it to the actual exterior choice or verify every allowed exterior family. This is standard finite implication/hitting-set reasoning. The note does not assert that four rows suffice for different exterior choices or arbitrary continuous variables, and direct exact comparison ties; no historical, runtime or field-use superiority.
