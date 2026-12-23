# Social Golfer schedules for 56 and 72 players

Run [rounds.py](rounds.py) with Python 3. The checker enumerates all pairs inside each group and rejects a repeated pair.

| Players | Group size | Rounds | Pair occurrences |
|---|---:|---:|---:|
| 56 | 7 | 8 | 1,344 |
| 72 | 8 | 9 | 2,268 |

For q = 8 or 9, label players by (x,y) with x drawn from q−1 elements of the field of order q and y arbitrary. In round r group by y−rx. Each group gets one player per x. A pair with unequal x determines a unique slope. The field representations use X³ + X + 1 modulo 2 and X² + 1 modulo 3. These polynomials have no roots in their base fields and are irreducible in their respective degrees.

For maximality use the [schedule reduction](golf.md) with k = q−1 and n = q+1. The same argument through the inverse permutations works unchanged for k ≥ 5. If an additional round existed, it would yield a sharply deranged family of q(q−1) permutations on q+1 letters, since every two non-partners meet once. [Adriaensen, Bamberg and Williford](https://arxiv.org/abs/2611.17855v1), Proposition 2.13 and Corollary 2.9, exclude the associated regular antipodal planes of orders 8 and 9.

This applies established finite-field constructions and a published obstruction. The Python check covers only the lower bounds. The upper bounds rely on the cited mathematics. For the earlier schedule tables see [Miller et al.](https://eprints.gla.ac.uk/377866/).
