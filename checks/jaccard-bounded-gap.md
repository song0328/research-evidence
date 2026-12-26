# Jaccard Metric Dimension, Question 6.1: Bounded Gap of at Most One

## Result
For the Jaccard metric on the power set 2^X of an n-element universe, the metric dimension and detecting number differ by at most one, resolving the boundedness half of Question 6.1; sharp at n=3.

## Source and scope
Primary/relevant source: https://arxiv.org/abs/2609.09146v1

The remaining all-n question (beta ≤ M) stays open; priority is not asserted. This is a scoped research result; historical priority has not been established. Not peer reviewed.

## Proof and reproducible evidence
Theorem. For every positive integer n, |M(n)−beta(n)|≤1. The upper difference M−beta≤1 is sharp. Proof. Let R be a minimum Jaccard resolving family. For equal-size subsets A,B, same intersection counts with R imply same Jaccard distances by Lemma2.1 (including both empty case). Thus R already separates all equal-size distinct subsets by counts. Append X itself as one intersection-count row: it gives |A|, so unequal sizes also separated. Consequently this augmented family is detecting, and M(n)≤beta(n)+1. Reverse bound is original source Theorem4.1; append X as Jaccard landmark to detecting family to obtain size and recover each intersection count. Combined gives desired absolute difference bound. Source's n3 sharp example (two Jaccard landmarks {1,2},{1,3}; M=3) or exact prior earlier work n6 beta4,M5 attains M−beta=1. This completely answers bounded-vs-growth half of Question6.1; full inequality beta≤M for all n remains unproved. No assertion of publication, theorem priority or graph causal advantage.

More exact formulation. Let tau(n) be minimum size of count family separating all pairs of equal size (all slices simultaneously, not just middle slice). Then tau≤min(M,beta) and max(M,beta)≤tau+1. Proof: count/distance equivalence conditional on cardinality; appending X resolves both count and Jaccard tasks. Thus M−1≤tau≤M. If tau<M, necessarily tau=M−1, then beta≤M. Potential counterexamples beta>M can occur only when tau=M and beta=tau+1. This reduces unresolved question to a sharp conditional-information boundary, not a solution. Also any exact second-order asymptotic of M carries to beta with additive O(1), vice versa; neither new second-order formula claimed.

## Independent verification and limitations
Primary Thm4.1 β≤M+1 credited. Exact n3 finite check and general same-size bridge. No firstness.
