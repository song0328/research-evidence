# A static criterion for large-gap swap orbits and the growth of double-gap obstructions

## Source and scope

This note addresses Question 8.2 of José Miguel Serradilla-Merinero, [Beyond quasi-ordinarization: swapping the multiplicity for a large gap](https://arxiv.org/abs/2612.26281v1), especially the single-step criterion and the orbit discussion. The result below is an independently written extension; historical priority and peer review are not established.

## 1. Static whole-orbit test

Let S be a numerical semigroup with g gaps, and let 2 ≤ k ≤ g. The transform deletes the smallest positive member and inserts the kth largest gap. Put n=g-k+1 and let A be the k−1 largest gaps of S. Let a_1<...<a_r be the positive members of S at most n; assume r≥1. Write b_1>...>b_r for the gaps above n not in A, and P for the members of S above n. These lists have the same length because [1,n] has n−r gaps, and all k−1 largest gaps lie above n.

At formal time t, the positive members are exactly

    P ∪ {a_j : j>t} ∪ {b_i : i≤t}.

As long as these states are semigroups, the transform follows this formula: the next removed member is a_(t+1) and the next inserted gap is b_(t+1). The entire orbit remains closed under addition if and only if the following sums avoid A:

* b_i+b_j for every i,j (including i=j);
* b_i+p for every i and p∈P;
* b_i+a_j whenever i<j.

Indeed, two original surviving members have their sum in the original semigroup, and the sum exceeds any removed low member. A sum involving a b_i lies above n and strictly above b_i; therefore it is neither a low gap nor an as-yet unfilled later b_j. The only potential missing sum is in A. Every listed forbidden sum occurs at the first time both summands are present, and conversely all violations have this form. Thus taking the earliest offending time gives the first failed actual step, without assuming any later formal state is valid. The terminal gaps of a successful orbit are [1,n]∪A.

For a finite checker, loop through b_i and c∈A and examine d=c−b_i>0. If d=b_j, the flagged time is max(i,j); if d∈P, time i; if d=a_j with j>i, time i. Membership in P is tested against the finite original gap set. With sorted lists and lookup tables the number of tests is O(r(k−1)), not a claimed runtime advantage over an equally indexed direct method.

Example: gaps {1,2,4,5,7,8,10,11,13,14,16,17,20,23}, g=14, k=4, n=11. The low members are 3,6,9; inserted members are 16,14,13. The first update is closed but the second fails because 14+9=23 is a fixed gap. Both endpoints alone are closed, so endpoint tests are insufficient.

## 2. Exact asymptotic degree of type-A failures

Fix k≥3. Count semigroups of genus g for which twice the kth largest gap x lies among the k−1 largest gaps A. The count, with or without the natural-domain condition, is Θ_k(g^(k−2)) as g→∞.

For the upper bound, counting gaps gives g−k+1 ≤ x, while the Frobenius number F satisfies 2x≤F≤2g−1. Consequently x and F have only O_k(1) possible values. The k−1-set A includes the specified gap 2x, so has O_k(g^(k−2)) possibilities. Each positive member y<x satisfies F−y>x and F−y is a gap by closure. Therefore y∈F−A, a set of at most k−1 candidates. Once A,x,F and these low members are fixed the full gap set is fixed. This proves the required upper bound.

For the lower bound set x=g−1, F=2x, and choose an arbitrary (k−2)-subset B of the integer interval [ceil(9x/8),floor(5x/4)]. Let L={2x−b : b∈B} and define the gaps as ([1,x]∖L)∪B∪{2x}. Their count is g and x is the kth largest gap. For fixed k and sufficiently large g, L is nonempty and its minimum is at most g−k+1. Every low member lies between 3x/4 and 7x/8. The sum of two low members is above all B but below 2x. The sum of a low and a high member exceeds the range of B; it cannot equal 2x because its complementary high summand would belong to B. Two high members sum above 2x. Hence these gap sets define numerical semigroups, in the natural domain, with the prescribed obstruction. Distinct B give distinct semigroups, and the count of available B is Ω_k(g^(k−2)).

This proves growth order, not equality to an ordinary polynomial, an exact leading coefficient, or a quasipolynomial formula in general.

## 3. Independent finite check

A separate exact closure oracle generates all numerical semigroups through genus 12: start with the empty gap set, and for each genus append a new largest gap no greater than 2g−1, retaining only sum-closed complements. This enumerates all gap sets because removing the largest gap from a numerical semigroup's gap set preserves closure. The genus counts are 1,2,4,7,12,23,39,67,118,204,343,592. For each generated valid-domain pair (S,k), compare the first offending time above against literal iterative swaps and full finite sum closure. In the independent check there were 4,661 pairs, 22 delayed failures, and zero discrepancies. The finite check is a control; the general statements rest on the proofs above.
