# Six independent finite checks

Run [`python -I finite.py`](finite.py) using Python 3 without optimization. The checks concern different models.

## Simultaneous zero forcing

In the six-dimensional hypercube, adjacent vertices differ by one bit. Start with the vertices at set bit positions of 0x69a9d5a8716612e7 (least significant position zero). Each blue vertex with just one white neighbor forces it blue. Take the union of targets before changing any colors. The known minimum size is 32. The replay takes 17 steps, exceeding 16 in [Conjecture 4.4](https://arxiv.org/pdf/2507.10826). It does not determine the maximum.

## Cyclic covering schemes

We need five columns over residues modulo nine such that all nine differences occur for each pair of columns. The five strings in the script exhibit ten rows. Fewer than nine rows cannot work. At nine rows each difference occurs exactly once. Subtract the first column row by row, permute rows to make the second column 0 through 8, then shift each remaining column by a constant to make its first entry zero. Each remaining column is a permutation and must also differ from the identity by a permutation. Of 40,320 possibilities, only 225 qualify. None of their 25,200 pairs realizes all differences. This excludes nine rows. Compare J. Combinatorial Designs, DOI 10.1002/jcd.70037 §6.

## Recurring calendar rules

The weekdays repeat on a 400-year Gregorian cycle. Count Fridays and dates numbered 13 in 2000–2399. The union contains 24,983 dates but two independent dispatchers produce 25,671 runs. Their intersection accounts for the 688 extras. Calendar semantics alone do not model a running timer.

## Photomask calibration

Use the three rows on each of days 2 and 4 from the [NIST calibration table](https://www.itl.nist.gov/div898/handbook/mpc/section3/mpc371.htm). Each pair admits an exact positive-slope fit. On three points the middle fitted value is a convex combination of endpoints. If maximum residual is ε, the observed middle value differs from endpoint interpolation by at most 2ε. Shifting the endpoint line by half that signed difference attains the bound. The minimum errors are 0.04079 and 0.16621 µm respectively. The 0.10 µm test in the archive is illustrative. NIST's own chart already flags day 4.

## Hangul round trips

Compare Python's NFD and NFC to the [Unicode Hangul algorithm](https://www.unicode.org/versions/Unicode16.0.0/core-spec/chapter-3/#G24646) on all 19 × 21 × 28 modern composed syllables. Then model a paired encoder and decoder that swap the last two trailing indices at one onset/vowel combination. The two errors cancel during a round trip. This is a synthetic negative control, independent of the Python implementation check.

## Translation-invariant Hamilton cycles

For [Peng et al., Question 1](https://arxiv.org/abs/2612.34241v1), consider the tournament on residues modulo 21 with arcs of steps 1 through 10. Suppose the arcs partition into ten Hamilton cycles invariant as a collection under translation by 1.

An orbit has size d dividing 21 and at most ten, hence 1, 3 or 7. Its representative cycle is invariant under translation by d. Quotienting the directed cycle by this subgroup gives a directed cycle on the d residue classes, one step leaving each class. Its d steps must be distinct: each chosen step consumes all 21 arcs of that step across the orbit. The steps sum to zero modulo d. At d = 1 the step must be coprime to 21 to visit all vertices. For d > 1 no step may be zero modulo d.

Step 3 forces a size-seven orbit, and 7 a size-three orbit. Together they exhaust all ten steps. In the three-cycle the steps all agree modulo three, hence all are 1 modulo three. With 7 required, the other two come from 1, 4 and 10. Their complementary seven-step sums are 34, 37 and 43, none divisible by seven. This rules out the cyclic decomposition at 21 only. Ordinary decompositions are a different question.
