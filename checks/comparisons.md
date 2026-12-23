# Two comparisons where the pairing matters

Run [comparisons.py](comparisons.py) with Python 3.11 or newer. It reads two pinned public Tailwind sources and the [NIST Pontius data file](https://www.itl.nist.gov/div898/strd/lls/data/LINKS/DATA/Pontius.dat). If direct access through Python is unavailable, pass a saved copy of Pontius.dat as the single argument, e.g. `python -I comparisons.py Pontius.dat`. The release used this option. All three hashes are checked.

## Replacing two colors

Use ten common named hues, grades 100 to 900, opaque sRGB, and a contrast ratio threshold of 4.5. Compare the [v1.9.6 defaults](https://github.com/tailwindlabs/tailwindcss/blob/v1.9.6/stubs/defaultConfig.stub.js) with [v3.4.17](https://github.com/tailwindlabs/tailwindcss/blob/v3.4.17/src/public/colors.js). There are 4,005 unordered pairs. For each direction keep a pair only if its starting combination passes and both single-color replacements also pass. Test whether replacing both simultaneously still passes.

Forward, all 706 eligible pairs passed. In reverse, six of 712 failed. This is an audit of a particular token substitution rule. The counts exclude pairs that fail a single replacement. The checker uses decimal arithmetic with 45 significant digits and tests for separation from the threshold. The examples do not establish a website incident.

## Pairing repeated loads

The NIST data have two ordered blocks of twenty responses. Their mean difference of 0.0001435 is invariant under pairing. Compare the absolute difference to twice the standard error of the paired differences. Matching equal loads gives 0.00012279 for this threshold. The unpaired calculation gives 0.40528.

The only pairing that clears the paired threshold is the original one. Indeed the sum and the two sums of squares are fixed, so minimizing the sample variance of differences is equivalent to maximizing the dot product. Both response lists strictly increase. Swapping an adjacent inversion strictly improves the product, so the best nonidentity pairing must be a single adjacent swap from identity. The script checks all nineteen. Even the runner-up has threshold 0.01550. This is a sensitivity analysis of the chosen rule. Physical drift and significance under a specific sampling model are separate questions.
