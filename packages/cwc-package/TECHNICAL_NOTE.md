# Fixed-core optima for binary constant-weight codes

Full technical note. Version 1, 11 December 2026.

This is a finite, computer-assisted result for the explicitly listed core and coordinate permutation. The argument below gives both reductions, all input definitions, witness checks, and an exact certificate-checking method. Candidate completeness requires the full enumeration command; the quick command alone does not establish it. No unrestricted optimum, record improvement, or priority claim is made.

## 1. Exact objects and statement

A word is a 32-bit integer. Coordinate 0 is its least significant bit. Its weight is the number of 1 bits; Hamming distance is the number of 1 bits in the XOR of two words. Every codeword in this note has weight 15. Distinct codewords must have distance at least 12.

The set S is defined extensionally by the 547 distinct integers in [core547.hex](data/core547.hex). The first line, `$BASE=16`, declares hexadecimal notation; every subsequent line is one word, with leading zero bits implicit. The listed file, not a verbal description or an undisclosed reconstruction, defines the core for this theorem.

The coordinate permutation sigma sends coordinate i to the i-th entry of this zero-based image list:

```
[26,21,3,12,17,30,8,7,19,28,10,5,24,23,1,14,
 27,20,2,13,16,31,9,6,18,29,11,4,25,22,0,15]
```

Thus bit i is sent to bit sigma[i]. The same convention and parameters are in [definition.json](definition.json). Direct composition verifies that sigma is not the identity and sigma^5 is the identity, so its order is exactly five. Direct application verifies sigma(S)=S. Pairwise checks verify that S is a valid code.

The two statements are:

- Among all valid codes T containing this S, the maximum cardinality is 646.
- Among those same codes with sigma(T)=T, the maximum cardinality is 642.

All files in the package are byte-identified by [manifest.json](manifest.json). The two extension witnesses are [completion646.hex](data/completion646.hex) and [completion642.hex](data/completion642.hex). Checksums identify the supplied artifacts; mathematical validity is checked separately.

## 2. Complete extension set

Define F as every weight-15 word x of length 32 whose distance from every word of S is at least 12. Since S is nonempty and d(s,s)=0, F and S are disjoint.

For equal weights, `d(x,s) = 30 - 2*popcount(x AND s)`. Therefore compatibility is exactly `popcount(x AND s) <= 9` for every s in S. This is the test used by [enumerate_candidates.py](enumerate_candidates.py).

The enumerator visits weight-15 masks in increasing integer order, beginning at `2^15 - 1`. Gosper's successor moves the rightmost movable 1 bit to the left and repacks the lower 1 bits into the least significant positions. In integer form:

```
low = x & (-x)
ripple = x + low
next_x = ripple | (((ripple XOR x) >> 2) // low)
```

For a nonterminal fixed-weight mask this is the smallest larger mask of the same weight: the ripple changes the lowest movable run, and the final expression packs the remaining lower bits minimally. Consequently there are no skipped or repeated masks. The process stops when the next mask is at least `2^32`. Arithmetic uses 64-bit masks so this final step does not overflow a 32-bit word.

There are exactly `binomial(32,15) = 565,722,720` masks. The full run visits all of them and accepts exactly the 240 distinct, ordered words in [candidates240.hex](data/candidates240.hex). The full verifier compares the entire resulting list, not just its count, with the supplied file. The included run receipt records a complete match.

The optional NumPy/Numba implementation is an accelerated exhaustive computation, not a proof-assistant formalization. Small-space tests compare its output against an independent combinations iterator. An interrupted or timed-out computation is reported as incomplete and cannot pass full verification. The time limit is checked between batches and excludes initial JIT compilation.

## 3. Reduction to an independent-set problem

Let G be the conflict graph on F: distinct x,y are adjacent exactly when `d(x,y) < 12`. This graph has 240 vertices and 680 edges. Its vertices are indexed by the ascending order in candidates240.hex.

If T is a valid code containing S, then every member of `T minus S` lies in F, and no two such members conflict. Hence `T minus S` is an independent set in G.

Conversely, if I is any independent set in G, every member of I is compatible with S by the definition of F, and every pair in I is compatible by independence. Therefore `S union I` is a valid code. This proves the exact identity:

```
maximum |T| with S contained in T = 547 + alpha(G).
```

No auxiliary linear code or restricted search universe is assumed. F is enumerated from the whole length-32, weight-15 space.

## 4. Exact finite upper-bound certificates

The package supplies [extension99.json](certificates/extension99.json). Its proof consists of 35 nodes, including 18 leaves. It is checked by `check_upper` in [proofcheck.py](proofcheck.py) using only Python integers.

A conflict clique contains at most one vertex of any independent set. At a leaf, let A be the remaining active vertices. The certificate supplies nonnegative integers n_j, a positive integer D, and conflict cliques C_j. The checker verifies every clique directly against G and checks, for each active vertex v:

```
sum(n_j for j with v in C_j) >= D.
```

For any independent subset I of A, sum this inequality over v in I. Since each clique contains at most one member of I and all weights are nonnegative:

```
D*|I| <= sum_j n_j*|I intersect C_j| <= sum_j n_j.
```

Thus `|I| <= floor(sum_j n_j / D)`. Clique membership outside A causes no difficulty: intersecting a conflict clique with A remains a conflict clique. The checker performs the covering inequalities and division exactly; it does not accept a floating-point objective or a rounded solver bound as a proof.

At an internal node, the checker verifies that the branch vertex v is active. Every independent set either excludes v, leaving `A minus {v}`, or includes v, contributing one selected vertex and leaving `A minus ({v} union neighbors(v))`. The node's bound is the maximum of the exclusion bound and one plus the inclusion bound. Induction on the finite tree proves its root bound. The supplied certificate gives `alpha(G) <= 99`.

The certificate producer uses floating-point linear programs to find rational-cover candidates and branch vertices. Those numerical computations are not trusted: the delivered certificate is checked independently with integer arithmetic. Regeneration is optional and uses a separate script and dependencies.

## 5. Unrestricted extension witness

Direct checks on completion646.hex establish 646 distinct weight-15 words, minimum distance at least 12, containment of S, and membership of every added word in F. Its 99 added words therefore give an independent set of size 99 in G.

Combining this lower bound with the preceding certificate gives `alpha(G)=99`. Section 3 then proves that the first restricted optimum is `547+99=646`.

## 6. Symmetry reduction and the optimum 642

A coordinate permutation preserves weights and Hamming distances. Since sigma(S)=S, the definition of F implies sigma(F)=F; this is also checked directly.

Every sigma-invariant extension is a union of complete sigma-orbits in F. The explicit decomposition contains 48 orbits, each of size five. Two orbits contain an internal conflicting pair and therefore cannot occur in a valid invariant extension. The remaining 46 are individually valid.

Define H on these 46 admissible orbits. Two orbits are adjacent if at least one cross pair of their codewords conflicts. H has 107 edges. Its indexing is deterministic: traverse candidate words in ascending order, record each previously unseen orbit, sort its members, and discard the internally conflicting orbits.

By the same two-direction argument as Section 3, unions of admissible orbits give valid extensions exactly when their vertices form an independent set in H. Since every orbit has size five:

```
maximum invariant |T| = 547 + 5*alpha(H).
```

[orbits19.json](certificates/orbits19.json) is a single rational clique-cover leaf. The same integer checker proves `alpha(H) <= 19`.

Direct checks on completion642.hex establish 642 distinct valid codewords, containment of S, membership of its added words in F, and sigma-invariance. Its 95 added words form 19 admissible orbits. Hence `alpha(H) >= 19`. Combining the bounds proves the second restricted optimum: `547+5*19=642`.

## 7. Independent reproduction

Extract the downloadable package and run the following from its directory:

```
python -S verify.py
```

This standard-library command checks hashes, input definitions, core validity, symmetry, both witnesses, the graphs and orbits, and both exact upper certificates. It deliberately reports candidate completeness as NOT RECOMPUTED. Its conclusion about code optimality is conditional on the supplied candidate set being complete.

To close that remaining dependency, use Python 3.13 and install the pinned full-enumeration dependencies in a virtual environment:

```
python -m pip install -r requirements-full.txt
python verify.py --full --max-seconds 300
```

A successful full run reports `FULL SPACE RECOMPUTED AND MATCHED`, visits all 565,722,720 masks, and checks both upper bounds and witnesses. A failure, timeout, or mismatching candidate list exits nonzero. [verification.json](verification.json) is a recorded run, not a substitute for rerunning the command.

`python -S tests.py` runs the dependency-free checker and corruption tests. `python test_enumeration.py` additionally checks exhaustive enumeration on small independent examples. The README documents optional certificate regeneration and file roles.

## 8. Provenance and limitations

The 646-codeword construction already appears in [A. E. Brouwer's public tables](https://aeb.win.tue.nl/codes/Andw.html). This note does not claim its first construction or a new value of the unrestricted A(32,12,15). The listed core, candidate set, permutation and completion witnesses come from the computational study documented here; their mathematical properties are checked from the files without requiring private research records or the historical core-discovery procedure.

This is a reproducible finite computer-assisted proof for two explicitly fixed problems. The graph upper-bound certificates are integer-checkable; the overall argument also relies on exhaustive candidate enumeration and ordinary executable checkers. It has not been formalized in a proof assistant. No claim of independent external review or mathematical priority follows from the checks.
