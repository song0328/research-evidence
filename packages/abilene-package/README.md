# Minimum monitor placement for exact link-delay identification: reproduction package

This package reproduces and checks every theorem of the accompanying note
"Exact minimum monitor placement for link-delay identification on Abilene, with
the same method on the IEEE 14-bus DC model" (`abilene.html`).

## What it establishes

All statements are for the exact linear models defined in the note.

1. **Abilene, fixed routing.** On the Internet Topology Zoo Abilene graph
   (11 nodes, 14 links, network date 2005-02, treated as undirected), with one
   fixed minimum-hop path per monitor pair (ties broken by the lexicographically
   least sequence of raw node-ID strings), exact path-delay sums between
   monitors determine all 14 positive link delays only if at least **10**
   monitors are used. Exactly two 10-sets work: all nodes except Houston (n5),
   and all nodes except Kansas City (n4). The best rank achievable with 9
   monitors is 13 (attained by 15 of the 55 nine-sets).
2. **Abilene, programmable routing.** If any simple path between two monitors
   may be measured, a monitor set identifies all link delays if and only if it
   contains the five degree-two vertices Seattle (n0), Los Angeles (n2),
   Chicago (n8), Washington DC (n9) and New York (n10). Hence the minimum is
   **5** and the minimising set is unique.
3. **IEEE 14-bus, DC model.** With bus 1 as angle reference and a station at a
   bus measuring the DC flow on every incident branch, the rank of the
   measurements equals 14 minus the number of connected components of the
   measured-branch subgraph. All 13 angles are identifiable with **4** stations
   and not with 3. Exactly two 4-sets work: {2, 6, 7, 9} and {2, 6, 8, 9}.

## Requirements

- Python 3 standard library only (`fractions`, `json`, `hashlib`,
  `xml.etree`, `urllib`, `unittest`). No third-party packages.
  Tested with CPython 3.13.7 on Windows. Every command is run with `python -I`
  (isolated mode); the scripts do not import each other.
- Network access once, to download the two input files (see "Input data").

## Commands and expected output

Run from the package root.

```
python -I fetch_data.py
python -I verify.py
python -I tests/test_tamper.py
python -I solve.py
```

`fetch_data.py` downloads the two input files from their original pinned URLs
into `data/` and checks their SHA-256. Expected last line: `DATA OK`.

`verify.py` is the independent checker. Expected output (the elapsed time
varies by machine; about 2 seconds on the test machine):

```
manifest_files: 9
abilene_simple_paths: 448
abilene_tied_pairs: 12
abilene_fixed_sets_ranked: 2048
abilene_fixed_witnesses: 64
abilene_fixed_inverse_entries: 784
abilene_fixed_determinants: ['2', '2']
abilene_fixed_best_rank_9: 13
abilene_programmable_inverse_entries: 392
abilene_programmable_determinant: -64
abilene_programmable_other_5sets: 461
ieee_sets_ranked: 1471
ieee_witnesses: 1363
ieee_inverse_entries: 676
elapsed_seconds: 2.0
ALL CHECKS PASSED
```

`tests/test_tamper.py` copies the package into a temporary directory, alters
one certificate (or one input byte) per test, and confirms that `verify.py`
rejects each alteration with a specific reason; one test confirms that the
untouched copy passes. Expected: `Ran 11 tests ... OK` (10 to 25 seconds on the test machine).

`solve.py` is the producer. It recomputes every certificate from the raw
inputs into `regenerated-certificates/` and compares them with the shipped
`certificates/`. Expected last line:
`regenerated certificates are byte-identical to certificates/` (5 to 8 seconds).

## What `verify.py` checks

It does not import `solve.py`. It parses the raw files with its own code,
enumerates all simple paths by an explicit stack search, selects the fixed
routes as the lexicographically least shortest paths (the producer uses a
breadth-first search instead), and uses its own exact Gaussian elimination over
`fractions.Fraction`.

- Data: SHA-256 of both input files against values hard-coded in `verify.py`.
- Manifest: SHA-256 of every package file against `manifest.json`, and that no
  unlisted file is present (skipped with `--no-manifest`).
- Abilene fixed routing: the 55 routes; the rank of all 2,048 monitor sets
  (histogram compared with the certificate); a nonzero integer kernel vector
  for each of the 55 nine-sets and each of the 9 failing ten-sets; for both
  optimal sets, 14 available routes with determinant 2 and an exact inverse
  (both products equal the identity); an explicit pair of positive delay
  vectors with identical observations.
- Abilene programmable routing: the five degree-two vertices; for each, that the
  direction +1/-1 on its two links is orthogonal to every one of the 448 simple
  paths not ending there; 14 explicit simple paths between those five monitors
  with determinant -64 and exact inverse; the eight witness-driven steps
  (each direction is in the kernel of the current rows, the added path is not
  orthogonal to it, and the rank rises by one).
- IEEE 14-bus: the 20 branch susceptances 1/(x * tap); the rank of all 1,471
  station sets of size at most 4 by elimination and by the component formula;
  a 0/1 kernel vector for each of the 364 three-sets and 999 failing four-sets;
  13 measured branches with nonzero determinant and exact inverse for both
  optimal sets.

## File guide

- `fetch_data.py`: downloads and hash-checks the inputs.
- `data/sources.json`: URLs, SHA-256, provenance and licence notes for the inputs.
- `solve.py`: producer of the certificates.
- `verify.py`: independent checker.
- `tests/test_tamper.py`: rejection tests.
- `certificates/abilene_fixed.json`: node labels, links, the 55 fixed routes,
  rank census, both optima with basis paths, determinants and inverses, the 64
  kernel witnesses, and the positive example.
- `certificates/abilene_programmable.json`: degree-two vertices and their
  kernel directions, the 14 basis paths with determinant and inverse, and the
  witness-driven construction.
- `certificates/ieee14.json`: branch data used, rank census, both optima with
  basis branches, determinants and inverses, the 1,363 kernel witnesses, and the
  near miss {2, 6, 9}.
- `manifest.json`: SHA-256 of every file above (not of itself, and not of the
  downloaded inputs, which are pinned in `data/sources.json` and `verify.py`).

Link vectors are indexed by the links sorted as pairs of ID strings:
0 n0-n1, 1 n0-n3, 2 n1-n2, 3 n1-n3, 4 n10-n8, 5 n10-n9, 6 n2-n5, 7 n3-n4,
8 n4-n5, 9 n4-n7, 10 n5-n6, 11 n6-n7, 12 n6-n9, 13 n7-n8.
IEEE vectors are indexed by theta_2, ..., theta_14.

## Input data, provenance and licences

The input files are **not** included; `fetch_data.py` downloads them.

- `Abilene.graphml`, from the Internet Topology Zoo source repository
  `sk2/topologyzoo`, commit `e278b1bdaafea5dac33883bf9c97401db4cd7347`,
  path `sources/Abilene.graphml`, SHA-256
  `cfe93d6f1f07d6f0cc8c3d602172bdd25c0db800faf8ca407735fba54060fff9`.
  The repository has no licence file and no explicit redistribution licence was
  found on topology-zoo.org, which asks users to cite S. Knight et al., "The
  Internet Topology Zoo", IEEE JSAC 29(9), 2011. The file is therefore fetched,
  not redistributed. The file records its own source as an Internet2 network map
  of February 2005. It is a yEd drawing with `edgedefault="directed"`; the
  analysis deliberately treats every edge as an undirected link.
- `case14.m`, from MATPOWER, repository `MATPOWER/matpower`, commit
  `e000d41c022759efd58d38765ad5c5d8081444f2`, path `data/case14.m`, SHA-256
  `2ffc4e1b734ae6c5e92dbe68b4e36010ed695a4bbcc4d065c74c4fbc39fcf3c1`.
  MATPOWER's code is BSD-licensed, but its LICENSE states that the case files
  are not covered by that licence. The file is therefore fetched, not
  redistributed. MATPOWER asks that use of its data files cite R. D. Zimmerman,
  C. E. Murillo-Sanchez and R. J. Thomas, IEEE Trans. Power Systems 26(1), 2011.

If a URL stops working, obtain the same file elsewhere, place it in `data/`, and
run `python -I fetch_data.py --offline`; it is accepted only if its SHA-256
matches.

## What is not claimed

No measurement of real delays or flows; no statement about the routing actually
used on Abilene, about cost, noise, conditioning or numerical stability; no AC
state-estimation result; and no new algorithm. Exact rank tests and kernel
witnesses are standard linear algebra.
