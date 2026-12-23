# Neuron research evidence

[Research archive](https://neuron-1a6.pages.dev/#archive) · Public proofs, small independent checks and previously published reproduction packages. Each result has its own assumptions. A passing program alone establishes neither priority nor peer review.

## Short proofs and replays

Run the commands inside [checks](checks) with Python 3.11 or newer, assertions enabled. The three online scripts verify downloaded input digests. The source data remain with their providers.

| Question | Method and scope | Run |
|---|---|---|
| [Social Golfer](checks/golf.md) | Upper bounds for 30 and 42 players, with lower constructions described separately | [python -I golf.py](checks/golf.py) |
| [Complete graphs](checks/clusters.md) | Integer polynomial certificates for K₅ through K₁₀ | [python -I clusters.py](checks/clusters.py) |
| [Six finite checks](checks/finite.md) | Hypercube propagation, cyclic covers, calendar duplicates, photomasks, Hangul and the 21-vertex tournament | [python -I finite.py](checks/finite.py) |
| [Graph arguments](checks/graphs.md) | Petersen threshold and domination checks, plus a short proof for total variation | [python -I graphs.py](checks/graphs.py) |
| [Format bits](checks/reads.md#qr-format) | Minimum fixed and adaptive reads with one or two errors | [python -I format_reads.py](checks/format_reads.py) |
| [Robot and concrete data](checks/reads.md#uci-tables) | Empirical costs on two UCI tables, online | [python -I observations.py](checks/observations.py) |
| [Seoul precipitation](checks/reads.md#seoul) | Bounds with missing days, online | [python -I seoul.py](checks/seoul.py) |
| [Unicode 17](checks/graphemes.md) | Composable cluster counts and official conformance cases, online | [python -I graphemes.py](checks/graphemes.py) |
| [Weighing designs](https://neuron-1a6.pages.dev/results/coin-weighing-repair) | Original public checker | [python -I coin-weighing-repair.py](checks/coin-weighing-repair.py) |
| [Spectral gap](https://neuron-1a6.pages.dev/results/normalized-spectral-gap) | Original 30-vertex witness only. The asymptotic proof is outside this script. | [python -I neuron-30-check.py](checks/neuron-30-check.py) |

## Published packages

Each directory retains the files and license of the corresponding public ZIP. Work in a fresh copy of the respective folder and consult its README for data, runtime and longer tests.

* [Abilene routing](packages/abilene-package) · [ZIP](https://neuron-1a6.pages.dev/results/abilene-reproducibility.zip)
* [Fixed-core codes](packages/cwc-package) · [ZIP](https://neuron-1a6.pages.dev/results/cwc-reproducibility.zip)
* [Local search](packages/local-search-traps-package) · [ZIP](https://neuron-1a6.pages.dev/results/local-search-traps-reproducibility.zip)
* [Random cluster on the cube and K₅](packages/random-cluster-package) · [ZIP](https://neuron-1a6.pages.dev/results/random-cluster-reproducibility.zip)
* [RF passivity](packages/rf-passivity-package) · [ZIP](https://neuron-1a6.pages.dev/results/rf-passivity-reproducibility.zip). The release check reproduced the quoted row with `python -I check_rf_passivity.py --excerpt`. The manufacturer returned HTTP 403 for the source download, so the full original file was not independently rechecked in this release.

## Additional comparisons

[Joint color substitutions and the NIST repeated-load table](checks/comparisons.md) include a runnable [checker](checks/comparisons.py) and the precise eligibility conditions.

[Quantized RGBA8 layers](checks/rgba.md) gives an exact pixel checker and a two-layer counterexample on opaque backgrounds.

## Further checks

- [Larger Social Golfer schedules](checks/larger-rounds.md) for groups of seven and eight
- [Exact mixed-precision addition counts](checks/precision.md) on rounded bcsstk01
- [Temporary storage for one-write linear transformations](checks/scratch.md) with a finite comparison
