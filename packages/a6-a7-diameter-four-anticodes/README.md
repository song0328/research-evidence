# Exact diameter-four anticodes in the root lattices A6 and A7

**Finite computer-assisted proof, independently replayed.** Define A_r = {x in Z^(r+1): sum x_i=0}, d(x,y)=sum |x_i−y_i|/2. The largest finite subset of diameter at most 4 has cardinality **505 when r=6, and 869 when r=7**. This establishes only those two instances of the proposed general anticode formula. It does not settle other ranks, all diameters, or classification of maximizers.

## Proof
A radius-2 ball has the stated cardinality (enumerated independently by the verifier) and diameter at most 4 by the triangle inequality. For the upper bound set T=506 or 870. Suppose a T-point family of diameter at most 4 exists. If its exact diameter δ is 1, 2 or 3, pick a diametral pair x,y and coordinates i,j with x_i−y_i positive and x_j−y_j negative. The point z=x+(4−δ)(e_i−e_j) has d(z,y)=4 and by triangle inequality d(z,a)≤4 for every old point a. Retain T points including z and y, so it suffices to exclude a diametral pair of distance 4. Diameter zero cannot contain T>1 distinct points.

Translate one endpoint to 0. Simultaneous coordinate permutation and sign reversal normalize each distance-four difference by its sorted positive and negative partitions of 4; interchanging the endpoints permits swapping the partitions. There are exactly 14 types for rank 6 and 15 for rank 7. Every vertex in a hypothetical family lies in the radius-4 ball about zero and within distance 4 of the other endpoint.

Process the types in the order recorded in each numeric certificate. Let B be the previously excluded types at the same target T. A pair is compatible if its distance is less than 4, or its distance is 4 and its normalized type is not in B. No hypothetical T-set can contain a previously excluded type, since the earlier anchored exclusion holds for the entire isometry orbit. In the current graph on all candidates near both anchors, iteratively delete a vertex when its degree in the surviving graph is strictly less than T−1. Such a vertex cannot belong to any T-clique. If fewer than T candidates remain, the anchored family is impossible. Otherwise, partition all surviving non-anchor vertices into classes, each pair in a class incompatible. A clique contains at most one from each class plus the two anchors. The supplied class count plus 2 is less than T. Thus the next type is universally excluded, and induction covers all types. The verifier checks every deletion, pair incompatibility, exact coverage, and the complete orbit list on newly generated raw points; it does not import exclusions between ranks.

## Reproduction
Download the three accompanying files in this directory and run `node verify.cjs`. No dependencies beyond Node.js are required. The numeric JSON contains only mathematical coordinate anchors, candidate counts, deleted indices and class indices. Candidate indices refer to the lexicographic raw radius-4 coordinate enumeration restricted by the current anchored guard. Independent execution yielded:
```json
[
  {
    "P": 12559,
    "orbits": 14,
    "caseUpper": [
      505,
      497,
      464,
      479,
      464,
      448,
      415,
      431,
      329,
      0,
      0,
      0,
      0,
      0
    ],
    "deletes": 4801,
    "colorPairs": 15917,
    "lower": 505,
    "lowerPairs": 127260
  },
  {
    "P": 33111,
    "orbits": 15,
    "caseUpper": [
      869,
      855,
      813,
      818,
      839,
      783,
      735,
      755,
      637,
      509,
      552,
      491,
      0,
      0,
      0
    ],
    "deletes": 5318,
    "colorPairs": 52956,
    "lower": 869,
    "lowerPairs": 377146
  }
]
```
This certificate is exact integer verification, not a numerical optimization tolerance. The direct unpruned final-anchor search had an unresolved bounded run for rank 7; that is not an impossibility theorem about other solvers.

## Context and limits
- M. Kovačević, [An isodiametric theorem and lattice diameter-perfect codes in A3](https://arxiv.org/html/2607.21037v1), 23 July 2026, Conjecture 7.1, Eq. (7.2), proposes the balanced anticode formula. The paper solves rank three and formulates the higher-rank generalization. Our result establishes two fixed diameter-four instances using a finite certificate.
- S. Schubr, [Maximum anticodes and balanced-anticode tilings in the root lattices A_n](https://research.luminaryoddities.org/LO-2026-0226), discusses high rank, large diameter, and diameter two, and tiling results at low rank; the earlier [edition 2](https://research.luminaryoddities.org/LO-2026-0226/v/2) was also compared. The available abstract covers different regimes. Current edition-3 direct page could not be retrieved in the latest review; priority and exhaustive literature coverage remain unconfirmed.
- No claim of world-first discovery, general conjecture resolution, or causal AI advantage. The numerical conclusion and its verifier can be checked independently of any priority claim.
