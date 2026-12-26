# The map at EOF does not determine future valid extensions

Scope: complete LF-separated ASCII lines, printable characters or tab; blank/comments; bare key tokens [A-Za-z0-9_-]+ separated by a dot with optional spaces/tabs around it; ordinary [key] headers (no space immediately after [ or before ]); assignment key = value with boolean true/false or signed decimal matching [+-]?(0|[1-9][0-9]*), signed64 only; leading/trailing horizontal whitespace and trailing ASCII comments allowed. Exclude other standard TOML features (quoted keys, arrays, inline tables, strings, floats, date/time, underscores in integers, base prefixes, CRLF, Unicode comments, partial chunks). Unsupported is not synonymous with invalid.

A reachable valid prefix state consists of typed tree T including empty table nodes, current header h, closed explicitly declared table paths C, and pending dotted-key paths P. Root path exists, not marked. On a header k, reject a scalar prefix or target k∈C∪P. Close all pending paths, empty P, instantiate all table prefixes of k, close k, set h=k. On a value assignment relative to h, check all proper nonempty relative prefixes h+k[:i] for scalar or C collision; reject occupied final key. Add table prefixes to P and tree, set the typed leaf. Crucially, neither current h nor its absolute ancestors are treated as relative dotted traversals; opening a header through a closed ancestor is legal when the target itself was not closed. These are the namespace flag rules of CPython tomllib for this restricted syntax. No FROZEN flag, list traversal or recursive flag operation occurs. Same state yields identical accept/reject and typed trees under each supported line, hence every supported suffix by induction.

Necessity on reachable states: if trees differ, the empty suffix distinguishes. If trees equal but current headers differ, append a globally fresh bare key, different absolute destinations. If tree/current same but C∪P differ, choose a table in the symmetric difference and append its absolute header, legal on implicit side, forbidden on marked side (pending finalizes on a header). Finally when C∪P equal but P differs, choose a pending path k on one side, closed on other. Reachability implies k is a strict descendant of h and no nonempty relative prefix of its path through k is closed on pending side: adding a dotted prefix checks exactly those prefixes and every intervening header clears P. Append a globally fresh scalar child through k, relative to h. Pending side accepts and closed side rejects. This proves exactly that the four-part state is the coarsest reachable-state partition for accept/reject plus typed tree observations, not independent bit-minimality for unreachable states. Every distinct equal-tree state has a one-statement minimal witness. No raw SHA authenticates a supplied checkpoint; provenance from verified prior parsing is necessary.

Actual source control: CPython v3.12.0 Lib/test/test_tomllib/data/invalid/dotted-keys/extend-defined-table.toml, blob c88c179d3c177408730d23f71600352587ccfb83. The prefix [a.b.c] LF z=9 LF [a] LF and alternate [a] LF b.c.z=9 LF have the same typed tree and current a. The actual suffix b.c.t=9 rejects first and accepts second. Another control [a] LF [a.b] versus [a.b] produces same tree and current but appending [a] distinguishes. Actual continuwuity/continuwuity taplo.toml commit 37983b33a2c221c565cc5c031dd5e5cfbdcab479 (SHA256 a35afda5888c57dc8fe2e3837b11ffabef502ccfe35bc338f16f251fc9f7f0f9, Git blob19feb4d22f0aaa2ca8f559e78874e74b7e9bbbcc) provides a real formatting configuration. Native header-state versus controlled root-dotted serialization differ on a new bare key; no Taplo runtime claim.

Public toml-test v1.6.0 archive SHA256 79ee1f9edef786e28cc54504179672071dbc7bad24d73348e8e7d7e766068abc, 79,497 bytes. From 118 key/table fixtures select the 22 satisfying stated regex line grammar; plus four supported CPython invalid examples (26 native expectations: 12 valid,14 invalid). Independent native original audit checks all 26, ten concrete distinctions, four actual rejected suffixes flip under alternate same-map prefixes.

Reproducible generated control: alphabet [a], [a.b], [a.b.c], [a.c], [b], [b.a], [b.a.c], a=0, b=true, a.b=1, a.b.c=1, b.a=0, c=-1, a.c=+1. Enumerate all sequences of 0..4 complete lines. For each accepted native prefix, obtain table paths and current header, observe native acceptance/typed tree after every absolute table header, every strict-current-descendant table's relative dotted fresh=0 child, and fresh=0. Group by typed map and current header, then by full probe vector (sort paths consistently and compare typed maps ignoring insertion order). Recent independent native-only Python replay gives 41,371 documents, 15,292 valid, 99,149 continuation calls, 7,601 map/current groups, 9,236 classes, sum over groups of binomial(class count,2)=2,704 distinct class pairs. Earlier state-vs-native audit classifies 2,690 open/sealed and 14 pending/finalized. No full reimplementation needed for behavioral count; native parser suffices. Exact theorem is the transition/witness argument, not an extrapolation of this finite corpus. Primary TOML standard and known parser state apply; no priority claim, no general performance or production security guarantee.

## Scope and sources

Restricted regex grammar at complete-line boundaries; not arbitrary TOML, application semantics, parser security, or production usage. Actual source controls are separate from generated documents.

Primary public source: https://toml.io/en/v1.0.0

Closest prior: https://github.com/python/cpython/blob/v3.12.0/Lib/tomllib/_parser.py — Known parser namespace flags and residual language; exact restricted reachable-state characterization, historical priority not claimed.

toml-test MIT, CPython PSF/underlying notices, continuwuity Apache-2.0. Link original, no source code/corpus bulk redistribution.

## Numerical certificate

```json
{
  "alphabet": [
    "[a]",
    "[a.b]",
    "[a.b.c]",
    "[a.c]",
    "[b]",
    "[b.a]",
    "[b.a.c]",
    "a=0",
    "b=true",
    "a.b=1",
    "a.b.c=1",
    "b.a=0",
    "c=-1",
    "a.c=+1"
  ],
  "counts": [
    41371,
    15292,
    99149,
    7601,
    9236,
    2704
  ],
  "sourceFixture": "https://github.com/python/cpython/blob/v3.12.0/Lib/test/test_tomllib/data/invalid/dotted-keys/extend-defined-table.toml",
  "sourceProduction": "https://github.com/continuwuity/continuwuity/blob/37983b33a2c221c565cc5c031dd5e5cfbdcab479/taplo.toml"
}
```
