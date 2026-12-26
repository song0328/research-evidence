# Exact composition under laminar full literal scopes

The source-grounded test uses [OR-Library SCP43](https://people.brunel.ac.uk/~mastjjb/jeb/orlib/files/scp43.txt) column costs and coverage, restricted to a constructed three-choice cyclic menu. It does not solve the original full instance. For binary decisions x1,x2,x3 in that menu, the saving objective is
Δ=−91x1+3x2+6x3−96(1−x3)x1−95(1−x1)x2−96(1−x2)x3.
The exact eight values in the declared binary order are 0,−187,−92,−184,−90,−181,−86,−82; independent enumeration gives max0. Separate positive terms alone would yield the loose bound12.

Reparameterize the objective as
−82x1 + [−95(1−x1)x2+9(x2−x1)] + [−96(1−x2)x3+6(x3−x2)]−96(1−x3)x1.
Every bracket is nonpositive on binary inputs, proving exact upper0, attained at zero. This is standard local-potential arithmetic.

For a separate conditional theorem, consider negative exact-pattern terms of the form κ−c·1[x_scope=t] with c≥0 and full variable scopes laminar (nested or disjoint). Let q_v be the number of distinct penalized patterns at scope v; keep K_v=1+sum of q_a over strict ancestor scopes. Before applying v's penalties, compute the top K_v+q_v distinct assignments from its additive child products, including singleton residuals. Each child has exactly that required quota. At most q_v assignments from this list are penalized, so every discarded assignment is bounded by one of the unpenalized retained candidates when feasible assignments are sufficient. With ties keep distinct assignments. This proves by induction exact top K_v after local penalties, and top one at the root. Product lists can be combined pairwise and truncated, polynomial in the explicit scope and occurrence table.

Both signs of literals must be accounted for in the FULL scopes. Laminarity of owner labels alone does not certify the condition; the additional variables participating in a penalty may create arbitrary overlaps. Example x1+x2−3x1x2: unconstrained greedy picks both, objective −1, while one chosen attains1. Precisely retaining the next distinct candidate before penalizing fixes it. This uses established dynamic-programming/top-K reasoning and is not a novel speed claim, field deployment, or AI-causal result.
