# A complete finite capacity gate with explicit physical premises

All coordinates in F3. Encode triples (a,b,c) by a+3b+9c; let representative of a nonzero projective point be min(code(x),code(−x)). Full projective plane has 13 reps. Here delete code9, leaving ordered T=[1,3,4,5,10,11,12,13,14,15,16,17]. A dual plane with normal n consists of actual members with n·t=0, ordered by the same projective normal codes. The plane P0 with normal1 consists of actual codes [3,12,15] (fourth missing). A phase map q:T→F3³ is assumed combined graph rank 6, is oriented by q(−t)=−q(t), and is linear on P0 but not on any other plane among the 13. Exactly three tags nonthin (incident to good plane), nine thin. Pair compatible iff among actual T there is a distinct third tag k in span(t_i,t_j) with t_k=a t_i+b t_j, a,b∈{1,2}, and q_k=a q_i+b q_j. Never use the missing point.

Explicit preceding physical packing hypotheses for this gate (the theorem below is conditional on these, not an independent proof of them):
* Each actual tag i has a nonempty short-residue set V_i⊂F3³. If i has any incompatible thin neighbor j (different physical tag), then |V_i|≥2. If such an incompatible pair both have size2, the earlier thin-period lemma forbids it; equivalently actual size2 tags form a clique after all nonthin/nonthin edges have been added to the compatibility graph.
* For any physical basis U=(u_1,u_2,u_3) of actual tags, one may select actual representatives v_{u_j}∈V_{u_j} and shear both q and V by the corresponding physical-linear maps, making basis values0. For i outside U and coefficients x in t_i=∑ x_j t_{u_j}, write residual q_i−∑x_j q_{u_j}. Each nonzero projective residual q class occupies a set of nonzero projective short directions, disjoint from every other nonzero residual class; no short zero in any such class. There are 13 directions total.
* For every nonzero residual class, the direction width of a member i known |V_i|≥2 is at least2 if all three x_j nonzero (antipodes forbidden by projected repair) or an involved basis axis u_j is thin and incompatible with i (its nonzero period plus changing actual basis representative excludes the antipodal pair). Every member of cardinality≥3 has width≥2 and width≥3 if all three coefficients nonzero (no antipodal pairs). These rules hold under all actual choices of basis representatives.

Let inc(i) set of incompatible thin neighbors, must(i)=inc(i) nonempty. Enumerate every actual physical basis (180). For each nonzero projective residual class c, set lower width w_c=maximum over its nonbasis members of 1+indicator(must(i) and (all x_j nonzero or some involved u_j∈inc(i))). If C=∑w_c>13, this basis excludes map. If not, let a_j count classes with w_c=1 and some must(i) member having x_j≠0, with must(u_j). Select different actual v_{u_j} (nonzero change). A width1 such class in original gauge must have two antipodal short points. Translation by nonzero multiple of change makes them nonantipodal (sum now nonzero), or hits forbidden zero. Consequently each such class has width≥2 in at least one of the two gauges, while all baseline widths persist. The two gauges have combined capacity≤26; necessary 2C+a_j≤26. This is not the invalid stronger assertion C+a_j≤13 in one gauge. A concrete abstract nonzero two-class control: old short pairs [3,6],[10,19], translated pairs [5,8],[9,18], using code representation, widths [1,2] then [2,1].

If both gates fail to eliminate, enumerate all clique subsets K of relaxed compatibility graph (not just maximal, includes empty). Actual size2 set must be among them. For each fixed K, a must-member i outside K has |V_i|≥3, so upgrade corresponding class lower width to≥2, or≥3 if x has all nonzero. A physical basis with upgraded total>13 excludes that K. If every clique eliminated, exclude map. No upgrade of unknown must=false simply because outside K.

Exact map enumeration, reproducible in any finite-field implementation:
1. Fix q(physical codes 1,3,10)=0 by linear shear (they are independent). Impose q linear on P0. This is a scalar row space of rank4 on 12 actual q columns (one signed relation on its three points + three gauge zeros). Independent free code order [4,11,13,15,17,5,14,16]. For each of 8 free values choose vector in F3³; normalize common phase GL by first occurrence of independent values to e1,e2,e3 and at each step allow every vector already spanned or the next canonical basis vector. Retain rank3. Complete orbit count recurrence F(0,3)=1,F(0,r<3)=0; F(n,r)=3^r F(n−1,r)+[r<3]F(n−1,r+1). F(8,0)=25,095,280; all and only surjective maps modulo phase GL. Solve the dependent entries by row elimination mod3.
2. Optional physical symmetry reduction that gives recorded counts: transformations (x,y,z)↦(a x+b y,c x+d y,e x+f y+z) with ad−bc≠0, all six parameters in F3, preserve the missing projective point. Keep those stabilizing P0: 108 transformations. When a transformed vector needs negation to canonical projective representative, negate corresponding q too. Re-gauge q on 1,3,10 and normalize free values in same order. The resulting map lies in same model and preserves every capacity test, good status, compatibility and rank. A seen set of normalized keys ensures each orbit processed once; all 25,095,280 seen keys checked complete. For speed optional prefix prune first five free values by stabilizer preserving assigned tags T\{5,14,16} (36 transforms). This is safe: these transforms need only assigned q to normalize and compare prefix, and can extend to whole maps; retaining lex least prefix preserves an orbit member. Either omit optimization (still exact) or compare normalized first-five sequence lexicographically. Exact original generator visits 1,369,084 full rank leaves after prefix pruning, 236,475 physical orbit reps; among them 207,965 have exact good plane mask1 (only P0 linear). Check good plane by taking first two actual points, interpolate third/fourth, compare q. Independent pair tests by direct third-point relation agree with exhaustive signed triple list. 
3. For every exact orbit map, run basic packing over all180 bases, then moving-representative test, then all clique subsets as defined. Recorded complete native independent outputs 207,575 basic, 1 moving, 389 clique, 0 open. Basic witness cap14:190139,16:17354,18:82. For 389 residual maps, all13,941 clique subsets excluded. The 390 residual maps and all witnesses were independently replayed in a third Python checker (not only summary counts). A complete reimplementation can enumerate 25,095,280 normalized maps directly instead of using prefix/orbit speedups; it may count more than 207,965 before physical equivalence but must find zero admissible maps under the same hypotheses.
4. Single moving-case witness q codes in T order [0,0,0,2,0,1,3,0,0,3,1,9], basis [5,15,17], C=13, a=[1,1,0]. Recent independent direct field code verified exact good plane, nine thin tags, 180 bases, basic max13, and moving violation also at basis [12,16,17]. This concrete map survives all basic capacities but violates two-gauge condition, showing why the extra step matters. 
5. Frozen canonical complete enumeration map SHA256 e2c96ad2594fca09c470b0a1b367c09672898baff7e777d7fa9d178d3c771269 and witness digest 660f90eb1bc13976287c43626ce3a4117e767f76ce9599994e2b83dac4965b30 for original traversal; digests depend on order, count and exact finite predicate do not.

This proves a finite conditional gate: the stated map and explicit prior physical assumptions cannot coexist. It does not independently establish the physical packing/repair assumptions, nor exclude other good-plane patterns or rank3 groups. No closure of original 19,683-point question. The projective reconstruction background is Pebody (2004); no priority claim.

## Scope and sources

Conditional finite phase-map gate only, assumes previously proved physical support and repair lemmas. Does not certify those premises or exclude other m=12 geometries, R⁴×F3 or the original 19,683-point problem.

Primary public source: https://www.cambridge.org/core/journals/combinatorics-probability-and-computing/article/abs/reconstructibility-of-finite-abelian-groups/AC34CE37E4EADC905C023A24E93C9951

Closest prior: https://doi.org/10.1017/S0963548303005807 — Conditional rank-one good-plane finite packing gate in a specific projective support model. Not complete m12 or global reconstruction; no firstness.

Original reasoning and numerical facts only; link underlying public source, no raw third-party source or private program redistribution.

## Numerical certificate

```json
{
  "aggregate": {
    "crossN": 39908,
    "mask": 1,
    "raw": 1369084,
    "orbits": 236475,
    "seen": 25095280,
    "exact": 207965,
    "hist": {
      "packFast:9": 207575,
      "clique:9": 389,
      "pack:9": 1
    },
    "openCount": 0,
    "open": [],
    "G": 108,
    "H": 36,
    "prefixPruned": 2396,
    "preN": 2542,
    "free": [
      4,
      11,
      13,
      15,
      17,
      5,
      14,
      16
    ],
    "fastHist": {
      "14": 190139,
      "16": 17354,
      "18": 82
    },
    "digest": "660f90eb1bc13976287c43626ce3a4117e767f76ce9599994e2b83dac4965b30",
    "mapDigest": "e2c96ad2594fca09c470b0a1b367c09672898baff7e777d7fa9d178d3c771269",
    "serial": 2701064
  },
  "fresh": {
    "T": [
      1,
      3,
      4,
      5,
      10,
      11,
      12,
      13,
      14,
      15,
      16,
      17
    ],
    "plane0": [
      3,
      12,
      15
    ],
    "bases": 180,
    "good": [
      0
    ],
    "thin": 9,
    "capMax": 13,
    "movingCases": [
      {
        "U": [
          5,
          15,
          17
        ],
        "cap": 13,
        "a": [
          1,
          1,
          0
        ]
      },
      {
        "U": [
          12,
          16,
          17
        ],
        "cap": 13,
        "a": [
          1,
          1,
          0
        ]
      }
    ],
    "allMapRankOrbits": 25095280
  }
}
```
