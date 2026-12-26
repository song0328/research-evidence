# Two infinite families of finite-set flag opposition graphs

**Scoped mathematical result.** Use `Gamma(n,{2,n-s})` for the opposition graph on pairs A⊂B⊂[n], |A|=2 and |B|=n−s. The exact independence numbers are:
- s=3, n≥7: α=4·C(n,5)+6.
- s=4, n≥11: α=5·C(n,6)+210.

The specific cover-shift relaxation defined below has optimum α+1/2 in the first family, and optimum α in the second. This is an equality of optimal values, not integrality of the entire polytope or equivalence to adding all componentwise-shift inequalities.

## Credit and scope

Klaus Metsch, [Erdős–Ko–Rado sets of flags of finite sets](https://arxiv.org/abs/2105.06764), poses the two-level independence problem, constructs the standard independent families and gives an induction method in a restricted range; the n=8, {2,5} independent-set bound is discussed in §6. Philipp Heering, [On the Erdős–Ko–Rado problem of flags with type {1,n−3} of finite sets](https://arxiv.org/abs/2506.20556), Lemmas 2.1, 2.11 and 2.12 establish the opposition condition and the existence of a maximum independent family closed under left shifts; his own theorem treats a=1. The exact values below use a finite matching certificate and transport it over fixed windows. We did not establish historical priority or peer review. No statement about s≥5, n=9,10 for s=4, or the whole flag problem.

## Proof

Write C=[n]∖B; A and C are disjoint. Two flags (A,C) and (A',C') oppose precisely when C∩C'=∅, A⊆C', and A'⊆C. Use zero-based coordinates. For a flag pick p∈B and the largest q∈C less than p, if there is one. Replace p by q in B and also in A if p∈A. Call this one cover shift. It is an ordinary componentwise left shift in the special case where the B set changes. A flag that can reach an opposite of itself by a chain of such shifts is called bad.

Define L_s(n) by maximizing the sum of x_f subject to 0≤x_f≤1, x_f+x_g≤1 for opposite pairs, x_f≤x_g for a cover shift f→g, and x_f=0 for bad flags. By Heering's shifting theorem a maximum independent family yields a feasible integral solution, hence α≤L_s(n). 

### Finite certificates

The included data and exact standalone verifier reconstruct the ordered flag universe, all cover shifts, each bad flag by reachability, and test every weighted inequality and matching edge. All objective coefficients are doubled integers. For s=3, n=7 the exact feasible primal and dual give 181/2; an independent family containing coordinate6 in C has size90. At n=8 a matching covers every nonbad flag containing 0 in C, into distinct opposite flags containing 0 in A: 79 pairs. For s=4, n=11 the exact dual gives2520; the independent family with coordinate10 in C has size2520, and the corresponding matching has1016 pairs. The matching and bounds are reproducible without trusting a solver output.

### Lift over windows

Suppose a matching at size w saturates every nonbad flag with 0∈C into distinct opposite flags with 0∈A. Let m=s+2 be the support size. For n≥w, use every w-subset W containing 0, transporting the finite matching by the increasing bijection. A global nonbad flag whose A∪C is contained in W remains nonbad in W. Otherwise a forbidden local cover chain lifts to the original ground set with omitted points passive in B∖A, with the same largest C-gap and opposite endpoint. Each such flag f with 0∈C is therefore paired in each of M=C(n−m,w−m) windows containing its support. Weight each pair by 1/M. Every left f gives total weight1; each right g receives at most1 since each contributing window must contain g's support and the local matching is injective.

Consequently the sum of x_f over the 0∈C class is at most the sum of 1−x_g over the 0∈A class; bad left flags contribute zero. The sum of these classes together is at most the number of 0∈A flags, (n−1)C(n−2,s)=(s+1)C(n−1,s+1). The remaining 0∈B∖A flags project to a feasible n−1 point solution by deleting 0. Coordinate0 cannot be a shift source (no earlier gap), and remains passive throughout; the opposite and bad constraints project exactly. Thus L_s(n)≤L_s(n−1)+(s+1)C(n−1,s+1).

For the lower bound, lift an independent family on the previous ground set with 0 in the passive middle, and add every flag with 0∈A. All C sets now omit0; every new flag requires 0 to be in the opposing C set if it is to oppose another flag, which is impossible. The old family preserves independence. This attains the same increase for α. Applying the recurrence from n=7 or11 gives the asserted integer optima, and directly gives equality of L_4 with α.

### Half-unit lower for L_3

For s=3 and i=n−7 use the standard family: (I) all coordinates below i are in B and n−1∈C, or (II) m=min A<i with every coordinate≤m in B. Both sorts are independent internally (for II, opposite would force m<m' and m'<m), and across the two sorts because m<i cannot belong to an opposing type-I complement. The family is closed under cover shifts, so it contains no bad flag. Its cardinality is the above integer optimum. On the final seven points W={i,…,n−1}, replace its indicator on flags supported in W by the exact n=7 primal. Every cover successor of a flag supported in W remains in W; omitted coordinates remain passive. For a window flag opposite an outside flag g, A_g⊆W and C_g has a point below i while containing both A_f points; then g belongs to neither I nor II, so its old value is zero. Also a positive outside type-I flag cannot shift into W: any outside A coordinate would need a smaller C-gap, which does not exist. A positive outside type-II flag cannot lose min A below i (no smaller C-gap). All remaining outside constraints hold by the independent shifted family. Hence the replacement is feasible and raises the objective by1/2, proving L_3=α+1/2.

## Reproduction

Run `node verify.js` from the folder containing `certificates.json`. Expected certificate summary:
```json
[
  {
    "base": 7,
    "s": 3,
    "flags": 210,
    "bad": 67,
    "objectiveTwice": 181,
    "integerLower": 90
  },
  {
    "base": 11,
    "s": 4,
    "flags": 6930,
    "bad": 2559,
    "objectiveTwice": 5040,
    "integerLower": 2520
  },
  {
    "window": 8,
    "s": 3,
    "flags": 560,
    "bad": 198,
    "left": 79,
    "right": 140,
    "matching": 79,
    "edges": 474
  },
  {
    "window": 11,
    "s": 4,
    "flags": 6930,
    "bad": 2559,
    "left": 1016,
    "right": 1260,
    "matching": 1016,
    "edges": 30480
  }
]
```
The exact same verifier logic was independently executed with original integer data; omitting a matching pair triggers an incomplete-matching error, and corrupting an opposition row triggers an invalid-edge error. No claims about physical runtime, full polytope integrality, or other flag types.
