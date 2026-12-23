# Local-search traps: reproduction package

This package accompanies the note "Two small local-search traps: the minimum
Kempe plateau opener and an eight-city metric 4-opt trap". It contains the two
witnesses, standard-library verifiers, an exhaustive small-graph search for
the colouring bounds, a re-implementation of a 300-instance TSP census, a
SHA-256 manifest and a tamper test. Standard library only (no third-party
packages); tested with Python 3.13. Every command below is meant to be run with `python -I` from this
directory (the scripts do not import each other).

## Contents

| File | Purpose |
|---|---|
| `data/kempe_witness_k3.json` | Graph on 8 vertices / 13 edges, 3-colouring, the Kempe swap and the improving move |
| `data/tsp8_trap.json` | The 8x8 distance matrix, the trap tour A, one optimal tour, expected histogram |
| `data/minimality_expected.json` | Expected outputs of the exhaustive searches |
| `verify_kempe_witness.py` | Lists all 16 single moves of the witness, checks the swap set is a Kempe component, costs 1/2/1/0 |
| `verify_kempe_family.py` | Builds the (2k+2)-vertex family for k = 3..15 and checks every single move, the swap and the final move |
| `search_kempe_minimality.py` | Exhaustive search over all graphs and colourings with given n, k (optionally at most m edges) |
| `verify_tsp_trap.py` | Metric check (512 triangle inequalities), all 2,520 tours, histogram by replaced edges, strict k-opt optima over all tours |
| `check_mixed_escape.py` | A neutral 2-opt then improving 3-opt path on a 9-city random instance (remark in the note) |
| `census_tsp_metric.py` | 150 Euclidean + 150 integer-metric 8-city instances: strict k-opt local optima above the optimum, k = 2..5 |
| `verify.py` | Runs everything above (short searches only unless `--full`) after checking the manifest |
| `tamper_test.py` | Shows that a one-byte change is rejected by the manifest and that semantic changes are rejected by the verifiers |
| `make_manifest.py` | Regenerates `manifest.json` (for maintainers) |
| `manifest.json` | SHA-256 of every other file |

## Commands

```
python -I verify.py            # under a minute on a laptop
python -I verify.py --full     # adds the long exhaustive searches (about 6 minutes)
python -I tamper_test.py
```

Individual checks, for example:

```
python -I verify_kempe_witness.py
python -I verify_kempe_family.py 15
python -I verify_tsp_trap.py
python -I search_kempe_minimality.py --k 3 --n 8
python -I search_kempe_minimality.py --k 3 --n 12 --max-edges 12
```

## Expected key lines

```
costs start/best-single-move/after-swap/final = 1/2/1/0
KEMPE WITNESS OK
KEMPE FAMILY OK for k=3..15
metric: 512 triangle inequalities checked, violations 0; off-diagonal range 10..20
tours enumerated: 2520; cost(A) = 88; global minimum = 86; tours at the minimum: 3
strict 4-opt local optima above the optimum: 1 e.g. [[0, 1, 2, 3, 4, 5, 6, 7]]
strict 5-opt local optima above the optimum: 0
TSP TRAP OK
MIXED ESCAPE PATH OK
CENSUS MATCHES PREVIOUS RUN
ALL CHECKS PASSED
TAMPER TEST PASSED
```

## What the computations do and do not show

* The theorems on 2k+2 vertices and on the edge count 13 + 10s + s(s-1),
  s = k-3, are proved in the note for every k >= 3. The family script checks the construction for k = 3..15
  only; the note proves it for all k.
* `search_kempe_minimality.py` enumerates every labelled graph for each
  canonical colouring (colour classes are consecutive blocks with
  non-increasing sizes). It confirms the bounds independently for the sizes
  listed in `data/minimality_expected.json` and nothing beyond them. For
  k = 3 those sizes, together with the fact that a strict local optimum with
  3 colours has minimum degree at least 2 (hence at least n edges), cover all
  graphs with at most 12 edges. For k = 4 the searches cover n <= 9 (the
  vertex bound); the k = 4 edge minimum 23 on 10 vertices was not checked
  by computation (a run with --k 4 --n 10 --max-edges 23 was stopped
  unfinished after about 30 minutes).
* The TSP statements about the instance are exhaustive and exact (integers).
  The census is a sample of 300 random instances, not an impossibility result.
* The distance matrix was originally found with a linear program; the LP is
  not included and is not needed: the verifier checks the matrix directly.
