# Exact certificate for MiniZinc 2017 k9_39: four transitions, 26 changes, objective 481

## Source and scope

The official [Time-Changing Graph Colouring benchmark](https://benchmarks.minizinc.org/problems/tc-graph-color/) lists k9_39 among the 2017 instances. We fix its [original JSON input](https://github.com/MiniZinc/minizinc-benchmarks/blob/3f5398f987dd38dcf21457c10b747d44b8b9ac08/problems/tc-graph-color/data/k9_39.json) (Git blob f102615c58607737e24235de793f208ee264aa72) and [model](https://github.com/MiniZinc/minizinc-benchmarks/blob/3f5398f987dd38dcf21457c10b747d44b8b9ac08/problems/tc-graph-color/tcgc2.mzn). The model assigns colors to all vertices at each state, requires proper colorings, limits each transition to nine changed vertices, and prioritizes earliest target arrival before total changes.

**Exact result for this instance:** 25 vertices, 112 source edge rows, five available colors, cap 9. The minimum state index is 5 (four transitions), with minimum total changes 26 at that index: objective 91×5+26=481. This independently reproduces the **already recorded 2017 optimum of 481** using a structural finite certificate. It is not a new optimum, a historical-priority claim, or a competition submission.

## Proof route

There are 22 vertices whose endpoint colors differ. If such a vertex changes once, an edge from another vertex currently holding its target color imposes an ordering of their change times. Directed cycles force the once-changing vertices in each strongly connected component to move simultaneously. Thus components of the induced dependency graph on once-changing vertices cannot exceed size 9. Deleting the changed vertices that use extra transitions is a necessary relaxation. Exact enumeration of 0, 1, or 2 deletions yields minimum maximum component sizes 21, 13, and 10 respectively. At least three changed vertices require extra moves. Total changes are therefore at least 25 under the same endpoints and cap, for any horizon.

With three transitions the cap gives total changes ≤27. Enumerate the possible allocation of 3, 4, or 5 extra changes over the 22 endpoint changes; unchanged vertices can use extras only in a return to their original color. For each admissible set, enumerate actual color histories; test original edge constraints, equality of times in each once-changing component, and the exact per-transition capacities. Independent original-row checkers exclude costs 25, 26, and 27. The latter two replays examine 41,164 and 544,678 candidate path tests respectively. Shorter paths also cannot work (padding with idle transitions is allowed).

At four transitions, cost 25 requires exactly three changed double-move vertices. All 128 component-size-feasible sets and their 4,962 raw path tests are exhausted, with no valid complete history. The constructive witness of cost 26 changes [5,9,3,9] vertices per transition and all 112 edge rows are proper in each of its five states. After reaching the target, repeat the target state to satisfy the original ten-state model. A later arrival has strictly worse objective regardless of total changes.

## Reproduction

The [certificate package](https://github.com/song0328/research-evidence/blob/5a1b522e11a56d15d715ab929bb290fdf38bb8a5/checks/minizinc-k9-39-certificate.json) contains four standalone original Python checkers and the computed positive witness. Obtain the original benchmark JSON from the pinned upstream link; do not substitute another edition.

Save the package as certificate.json in a fresh working directory. Extract its files using Python:

```python
import json, pathlib
p = json.load(open("certificate.json"))
for name, source in p["files"].items():
    pathlib.Path(name).write_text(source)
```

Save the pinned upstream input as instance.json. Its Git blob hash must match the value above. Then run:

```sh
python3 scc_guard.py > scc_guard.json
python3 check25.py
python3 check2627.py 26
python3 check2627.py 27
python3 H4-check25.py
```

Independent root execution returned all exact checks passing, H3 infeasible, H4 cost25 infeasible, H4 cost26 witness, and original objective 481.

## Comparator and limits

In the recorded time-boxed trial, the original direct one-hot MIP and a version with cycle-derived cuts both timed out at 15 seconds without a certified solution; a separate H4 direct feasibility MIP also timed out. The subsequent exact proof was a different, posthoc decomposition, not a controlled comparison of cumulative time. SCC and finite CSP methods are standard. The result does not establish an AI or DREX causal benefit, speed superiority, novelty, a new universal algorithm, or that other solvers cannot solve this instance. The [2017 official raw results](https://github.com/MiniZinc/minizinc.github.io/blob/main/public/challenge/2017/results.json) explicitly record k9_39 at benchmark index 89: 12 solver configurations have result SC (completed search) and objective 481. OR-Tools LCG free recorded 481 at 14.102 s and completed at 14.649 s under 2017 contest conditions. Those timings are not an apples-to-apples comparison. Accordingly, this work is an independent alternative certificate of the known optimum, not evidence of a previous solver bottleneck. Historical novelty of the specific structural certificate is unconfirmed.
