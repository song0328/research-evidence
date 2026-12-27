# Carry-free seeds for progression-free subset sums

For distinct positive integer generators A, denote the set of all subset sums (including zero) by H(A); g_k(n) is the least possible maximum of n such generators whose subset sums contain no nonconstant k-term arithmetic progression.

Choose integer B≥2 and a nonempty set A with sum(A)<B. Put S=H(A). Assume that for every x mod B and every nonzero d mod B, at least one of the k residues x,x+d,…,x+(k−1)d is outside S. This includes repeated-residue progressions, not just progressions with distinct residues.

For t≥1 form the distinct generators B^j a, a∈A, 0≤j<t. Their subset sums are exactly the t-digit base-B strings with all digits in S (no carries). If a nonconstant integer progression x_i=x_0+i d lay in this set, reverse it so d>0 and take the largest s with B^s dividing d. Digits below s agree for all x_i; the digit at s forms a modular progression of nonzero step d/B^s mod B. This contradicts the seed condition. If s≥t, d≥B^t is already impossible. Truncating unused generators gives g_k(n)≤max(A) B^(ceil(n/|A|)−1), hence the all-n limsup upper bound B^(1/|A|).

Three exact seeds:

* k=4: B=19, A={1,7,8}; S={0,1,7,8,9,15,16}. Max cyclic run lengths for d=1,…,9: 3,2,2,2,2,2,3,3,2.
* k=5: B=23, A={1,3,4,7}; S={0,1,3,4,5,7,8,10,11,12,14,15}. Max run lengths d=1,…,11: 3,4,4,4,4,2,3,4,3,4,4.
* k=6: B=47, A={1,2,6,7,14}; S={0,1,2,3,6,7,8,9,10,13,14,15,16,17,20,21,22,23,24,27,28,29,30}. Max run lengths d=1,…,23: 5,3,4,4,3,5,5,4,3,4,3,3,3,3,3,2,4,2,4,4,4,3,4.

Negative steps reverse the progression, so the table checks every nonzero step. These yield upper rates 19^(1/3),23^(1/4),47^(1/5), strictly smaller than the 2026 Korsky bound for these k, namely 5^(2/3),5^(1/2),7^(2/5), since 19<25,23<25,47<49. The smallest-prime comparison for the prior bound follows because log(p)/(p−1) decreases below k while log(p) increases above k.

A direct finite sweep of ascending positive seed elements of those specific cardinalities and strictly smaller bases tested 339,448,35,900 candidate seeds respectively, none meeting the cyclic condition. This does not prove optimality over seed sizes or other construction methods. On switching each listed seed to B−1 there is a repeated modular step B/2 (of that smaller even modulus), showing why distinct-residue-only checks would be wrong.

Reference: Samuel Korsky, [Arithmetic Progression-Free Subset-Sum Sets](https://arxiv.org/html/2606.24139v1), 23 June 2026, Theorem 1.3 and Section 6, establishes a general restricted-digit rate. This note compares the three explicit seeds to that prior; the generic carry-free strategy is not asserted to be new. General k, exact g_k, and historical priority are unresolved.
