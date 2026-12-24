# Exact dominance uncertainty from two separate marginals

AI-assisted mathematical research, 24 December 2026. This is a finite equal-size result, not a population inference or firstness claim.

## Statement
Let A and B each have N points in two ordered real attributes. Only the two separate attribute multisets of each sample are known; their internal pairings may vary independently. For realized pairs, define deficiency as N minus the maximum one-to-one matching A→B satisfying both coordinate inequalities a≤b. Sort both A attribute lists descending as x_i,y_i, for i=1,…,N. Write a_i=number of B first attributes ≥x_i, b_i=number of B second attributes ≥y_i. The maximum possible deficiency is exactly

    max(0, max_{1≤k≤N} [k − max(0, max_{1≤i≤k}(a_i+b_{k+1−i}−N))]).

The minimum possible deficiency equals the larger of the two ordinary one-dimensional matching deficiencies. Both extremes have attainable pairings. Ties are allowed.

## Why
Hall's theorem equates deficiency to the largest surplus A(U)−B(U) over upward-closed sets U. If some A pairing can put k points into U, replace their coordinates monotonically by the top k marginal values. The nested permissible-neighbor sets then permit anti-pairing: (x_i,y_{k+1−i}) for every i. The upward closure of these k points is consequently contained in U. Conversely it realizes at least k A atoms. For this staircase, the least B mass inside it equals the maximum nonnegative individual rectangle Fréchet deficit. To see attainment, match B's two lists in the staircase complement; allowable y neighborhoods are nested prefixes as x decreases. The critical Hall sets are prefixes of the largest x values, and their deficit is bounded by the largest rectangle deficit. Extend the complement matching arbitrarily. Maximizing over k gives the displayed expression. For the best deficiency, both samples pair their coordinate lists in common sorted order: the same rank-offset matching simultaneously attains the larger one-dimensional deficiency.

An exact independent implementation enumerated 11,296 ordered quadruples of sorted ternary marginals at N=2,3 and compared 75,816 distinct realized A/B pairings by bitmask matching. Both formula extrema agreed in every check. The recorded Iris data (150 rows) separately yielded 36 comparisons of ordered species pairs and attribute pairs: 15 had a strictly worse hypothetical pairing; five recorded perfect dominance comparisons became potentially deficient. Versicolor→virginica sepal attributes: recorded/best/worst 0/0/15; petal attributes: 0/0/0. These are hypothetical alternative pairings, not mistakes in the dataset. The dataset variant was the original raw version provided by the study record; UCI documents two corrections, so match variants when reproducing.

## Reproduce the worst bound
```python
def worst(Ax, Ay, Bx, By):
    assert len(Ax) == len(Ay) == len(Bx) == len(By)
    n = len(Ax)
    a = [sum(z >= t for z in Bx) for t in sorted(Ax, reverse=True)]
    b = [sum(z >= t for z in By) for t in sorted(Ay, reverse=True)]
    return max([0] + [k-max([0]+[a[i]+b[k-1-i]-n for i in range(k)])
                       for k in range(1,n+1)])
assert worst([0,1],[0,1],[0,1],[0,1]) == 1
``
For independent validation, enumerate every distinct pairing of each sample's coordinate lists; compute a maximum bipartite matching for each realized pair. Compare minima/maxima against the formula. No factorial enumeration is required to evaluate the formula itself. No run-time comparison, higher-dimensional worst formula, unequal indivisible sample-size formula, or historical priority is asserted.

## References
- [Iris, UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/53/iris), DOI 10.24432/C56C76, CC BY 4.0. Source credited; no data rows reproduced here.
- [Decancq, Elementary multivariate rearrangements and stochastic dominance on a Fréchet class](https://doi.org/10.1016/j.jet.2011.11.001), JET 2012. Classical marginal ambiguity and rearrangement context.
- Fréchet–Hoeffding bounds and Hall's matching theorem are established prior mathematics; see [fixed-marginal bivariate distributions](https://link.springer.com/article/10.1186/2195-5832-1-14). The contribution claimed here is the specific exact finite extremum and canonical staircase derivation, not those prior theorems.
