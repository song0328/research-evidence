# Random-cluster edge correlation for 0 < q < 1: certificates for K5 and the 3-cube

## What this package proves

Let G be K5 (5 vertices, 10 edges) or the 3-cube Q3 (8 vertices, 12 edges),
both given exactly in `inputs/`. For a set A of edges let k(A) be the number of
connected components of (V, A), isolated vertices included. The random-cluster
measure with a common edge weight is

    mu(A) = q^k(A) lambda^|A| / Z(q, lambda),   Z = sum over A of q^k(A) lambda^|A|.

**Theorem.** For G = K5 and G = Q3, for every pair of distinct edges e, f
(45 pairs for K5, 66 for Q3), every 0 < q < 1 and every 0 < lambda < infinity,

    Cov_mu(X_e, X_f) < 0.

The statement covers the whole open parameter region, not a grid of sample
points. The argument is in the accompanying note; in short: with
p = lambda/(1+lambda), the covariance equals -C_ef(p,q)/A0(p,q)^2 where A0 > 0,
and C_ef is written as

    C_ef(p, q) = sum_{i=0..2m} sum_{j=0..2n} d_ij p^i (1-p)^(2m-i) q^j (1-q)^(2n-j)

with integers d_ij that count states of two explicit events in a product of
2m Bernoulli(p) and 2n Bernoulli(q) variables. If all d_ij >= 0 and one is
positive, then C_ef > 0 on the open square. The files in `certificates/` contain
these tables for every pair, and `verify.py` checks them from the definition.

Not proved: other graphs, non-uniform edge weights, negative association,
q = 0, q >= 1, infinite graphs, or the general Grimmett-Winkler conjecture.
A negative d_ij would only mean "not certified"; it is not a counterexample.

## Requirements

Python 3.10 or later, standard library only. Recorded runs used Python 3.13.7.
Run every command from this folder. `-I` (isolated mode) is recommended.

## Commands and expected output

### 1. Independent verification (about 2 seconds)

    python -I verify.py

This checks the SHA-256 of every file listed in `manifest.json`, then for each
graph enumerates all 2^m edge subsets, counts components by breadth-first
search, rebuilds every coefficient table, compares every cell of the declared
left, right and difference tables, checks the sign condition, and checks the
exact identity Cov = -C/A0^2 against the covariance computed directly from the
definition at five interior rational points (q, lambda) and the control q = 1.
`verify.py` does not import `certify.py` or `bernstein_certificate.py`.

Expected output:

    manifest: 11 files, 0 hash mismatches
    K5: n=5 m=10 subsets=1024 pairs=45 bidegree=(20,10)
      cells compared=31185 mismatches=0 structural problems=0
      strict negative pairs=45 zero pairs=0 uncertified pairs=0 (min positive coefficients in a pair=77)
      covariance identity checks=270 failures=0
      outcome=certified
    cube: n=8 m=12 subsets=4096 pairs=66 bidegree=(24,16)
      cells compared=84150 mismatches=0 structural problems=0
      strict negative pairs=66 zero pairs=0 uncertified pairs=0 (min positive coefficients in a pair=174)
      covariance identity checks=396 failures=0
      outcome=certified
    VERDICT: CERTIFIED

Exit status 0 = certified, 1 = mismatch (a table or file does not match the
definition), 2 = data consistent but some coefficient negative (uncertified).

### 2. Regenerate the certificates (under 1 second each)

    python -I certify.py --input inputs/K5.json --output my_K5.json
    python -I certify.py --input inputs/cube.json --output my_cube.json

Expected output:

    {"name": "K5", "edge_pairs": 45, "certified": 45, "uncertified": 0, "negative_coefficients": 0}
    {"name": "cube", "edge_pairs": 66, "certified": 66, "uncertified": 0, "negative_coefficients": 0}

The regenerated files are byte-identical to `certificates/K5.json`
(SHA-256 d26b6567...86f5) and `certificates/cube.json` (800fc75a...55a7).
A regenerated file can be checked with

    python -I verify.py --input inputs/K5.json --certificate my_K5.json

### 3. Tests (about 4 seconds)

    python -I test_package.py

Expected: ten lines `PASS test_...` and `10 tests passed, 0 skipped`. The
tests check that a certificate with one changed difference cell, a zero cell
made negative, one changed left-table cell, a missing pair, or a mismatching
graph is rejected with exit status 1; that the nonnegative polynomial (1-2p)^2,
whose raw coefficients are (1,-2,1), is reported as uncertified, not refuted;
that the triangle has covariance -12/529 at (q, lambda) = (1/2, 1) and +3/196
at (2, 1), outside the theorem's range; that the triangle's d-table agrees with
the hand-derived closed form C_ef = q^2(1-q)p^3(1-p)^2(q(1-p)+p); and that
`certify.py` reproduces both shipped certificates byte for byte.

`expected_output.txt` records the actual output of all three steps.

## Your own graph

Input format (vertices 0..n-1, simple undirected edges):

    {"name": "my_graph", "vertices": 4, "edges": [[0,1],[1,2],[2,3],[3,0],[0,2]]}

Then run steps 1 and 2 with `--input`/`--certificate`. Both scripts enumerate
all 2^m edge subsets, so each additional edge roughly doubles the running time;
only m = 10 and m = 12 (the two graphs here) have been timed. The
coefficient test is sufficient, not necessary, so some graphs may come out
uncertified even if the covariance is negative.

## Files

- `inputs/K5.json`, `inputs/cube.json`: the two graphs (vertex and edge lists).
  Edges are indexed 0..m-1 in the listed order; certificate pairs use these
  indices. The descriptive `law` and `domain` strings are not read by the code
  (the phrase "no bunkbed structure" is a leftover from the template the
  inputs were written from); they are kept so that the inputs match the
  certificates, which embed the input verbatim.
- `certificates/K5.json`, `certificates/cube.json`: for every pair e<f the raw
  count tables `left` (event L_ef), `right` (event R_ef) and
  `certificate.difference` (d_ij = left - right; cells absent from the sparse
  table are 0). Also the bidegree (m, n) tables `accepted_counts` (A0),
  `marginals` (B_e), `joints` (B_ef), and the (|A|, k(A)) histogram of all
  subsets. Keys are "i,j" with i = open edges, j = open vertex coins.
- `certify.py` + `bernstein_certificate.py`: the certifier that produced the
  certificates (union-find components).
- `verify.py`: the independent verifier (breadth-first-search components,
  separate code path).
- `test_package.py`: corruption tests and controls.
- `expected_output.txt`: recorded output.
- `manifest.json`: SHA-256 of every other file.

The certificates were first computed on 10 December 2026 and are shipped
unchanged; the verifier output above was recorded on 11 December 2026.
