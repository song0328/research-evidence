# Recovery is a complete-roster matching certificate, not an inverse of rounding

Given equal-cardinality exported slots and an immutable catalog with distinct exact canonical IDs, assume each catalog ID occurs exactly once in the export. Connect slot b to catalog item a iff the declared deterministic rounding of a's canonical integer equals b's observed token and each retained nonempty auxiliary key agrees. Unknown observation keys are wildcards. A valid global reconciliation is exactly a perfect matching in this graph.

If no perfect matching exists, maximum-matching alternating reachability gives a Hall witness S on the slot side with |N(S)|<|S|; the witness is checkable just from graph edges. If one perfect matching M exists, contract every matched pair to its slot vertex i. For every nonmatching allowed edge i→M(j), insert directed arc i→j. Any other perfect matching differs by disjoint alternating cycles (the permutation of matched endpoints); conversely flipping a directed cycle gives another perfect matching. Thus each nonmatching edge is possible in some perfect matching iff both its endpoints are in one strongly connected component. The assigned edge at i is forced in every perfect matching iff its SCC is a singleton. A component partition with within-component paths and a topological order of inter-component edges is a complete checkable certificate. Never report an arbitrary matching edge as recovered when not forced.

Public NASA Exoplanet Archive HPIC v1.0 (Tuchow, Stark & Mamajek 2024), static archive https://exoplanetarchive.ipac.caltech.edu/data/Contributed/MissionStars/HPICv1.0.tgz with SHA256 0635976afddc2525e19bf88b8fc1d7c2452e42c9448b2eded148e0a65152a943, member full_HPIC.txt SHA256 23ee68f5ff288471696915bcf5bde9537a45a56fc3b6ca7ab6e34cb776752843. Parse pipe-delimited rows. Of 12,944 original records, 356 have literal null Gaia DR3 ID; retain the 12,588 unique positive decimal strings. Alternate keys tic_id, hip_name, tm_name, tyc_name; literal null or empty is missing. Sort by exact string ID; simulate export with row order shuffled by Python Random(20261223). Assign opaque slot indices. Convert ID to integer then IEEE binary64 with nearest-even and return its rounded integer as a decimal string; never encode original ID as JSON numeric. Additional controls use p=5/6 significant decimal digits, half-even. Modes retain none, all present, or mixed one key by slot mod4 (TIC,HIP,2MASS,none). Only original source values generate export, truth not used in candidate graph.

Critical actual pair: Gaia IDs 5897472856047977472 and 5897472856047977856 both round to 5897472856047977472; share 2MASS designation J14305887-5406051, second has TIC 291040350, first lacks it. Slot 7971 with TIC and 2MASS fits only second; slot 8354 with 2MASS fits both. Complete roster forces first to slot8354. In order [7971,8354] with catalog [first,second], candidate sets [[1],[0,1]], unique assignment [1,0]; deliberately duplicate retained TIC into second slot yields [[1],[1]], Hall shortage although neither row has zero candidates. This negative is a simulated corrupted observation, not a source error.

Nine mode results (local singleton/global forced/unresolved): p5 none 9198/9198/3390, all12540/12556/32, mixed11185/11913/675; p6 none10647/10647/1941, all12540/12556/32, mixed11732/12179/409; binary64 none12426/12426/162, all12587/12588/0, mixed12513/12552/36. Binary64 has 81 nontrivial buckets of size 2. Replay by grouping both sides into token buckets; enumerate all permutations within each finite bucket and filter auxiliary keys, then count forced assignments as those common to every surviving permutation. Root independently fetched and hashed the archive and replayed all 12,588 binary64-all slots, zero unresolved. Original separate verifier independently implemented integer-bit rounding and bucket enumeration for all nine modes (largest bucket 6). Recent direct pair arithmetic and graph verify the displayed boundary. Complete source, valid surviving keys, immutable same release and exact rounding are essential. No recovery guarantee for missing/doubled or cross-release rows. Classical matching and SCC methods suffice; no speed claim.

## Scope and sources

Controlled simulated export, complete same-release immutable roster and correct surviving identifiers are essential. Ambiguity is retained if not forced; no actual catalog corruption or astronomical crossmatch.

Primary public source: https://doi.org/10.26133/NEA39

Closest prior: https://doi.org/10.1112/jlms/s1-10.37.26 — Hall and alternating-cycle/SCC classification; not a new matching theorem.

Nonpersonal astronomical identifiers and numerical facts; link NASA source rather than copying catalog.

## Numerical certificate

```json
{
  "projection_sha": "c805a69c496895879f585c5af2764fe91f0b275693667843f358a9ed0280155d",
  "rows": [
    {
      "p": 5,
      "mode": "none",
      "edges": 16844,
      "row_unique": 9198,
      "global_forced": 9198,
      "globally_ambiguous": 3390,
      "graph_sha": "1dde252d75b002f72aa8041afb01733e0693afda6576e9d90fdbf9ce3904f26e"
    },
    {
      "p": 5,
      "mode": "all",
      "edges": 12640,
      "row_unique": 12540,
      "global_forced": 12556,
      "globally_ambiguous": 32,
      "graph_sha": "6e25ae7db107c09054dcdcffdf61b0e2e1658919753b56dd01a7a5cf77f3782a"
    },
    {
      "p": 5,
      "mode": "mixed",
      "edges": 14334,
      "row_unique": 11185,
      "global_forced": 11913,
      "globally_ambiguous": 675,
      "graph_sha": "76870f4900a6a6e986f6dc63b24ad82c9eedfa713f1d1c574a67af15045960d8"
    },
    {
      "p": 6,
      "mode": "none",
      "edges": 14676,
      "row_unique": 10647,
      "global_forced": 10647,
      "globally_ambiguous": 1941,
      "graph_sha": "8310ca2b59fb746fb20bf0bb0c3f6f5921b5c73bd3d00ea4b167be59bc0de863"
    },
    {
      "p": 6,
      "mode": "all",
      "edges": 12638,
      "row_unique": 12540,
      "global_forced": 12556,
      "globally_ambiguous": 32,
      "graph_sha": "f6c44034afa50dbaf0369f95a3bb092babc745f67ae1de54036f900022a29faa"
    },
    {
      "p": 6,
      "mode": "mixed",
      "edges": 13512,
      "row_unique": 11732,
      "global_forced": 12179,
      "globally_ambiguous": 409,
      "graph_sha": "7aa9e53b47bf89338917cc85fd43625398fe4ccf1802aa0881661e999a3db816"
    },
    {
      "p": "float64",
      "mode": "none",
      "edges": 12750,
      "row_unique": 12426,
      "global_forced": 12426,
      "globally_ambiguous": 162,
      "graph_sha": "149a3e52dc4ac168f58b79d3cfc920eadd0f6008edbfab48fdcbfb516fe28cbe"
    },
    {
      "p": "float64",
      "mode": "all",
      "edges": 12589,
      "row_unique": 12587,
      "global_forced": 12588,
      "globally_ambiguous": 0,
      "graph_sha": "f8c11c59c58241a59a47d4b9df015406b7176dee4e3ce7aaa05c1233cca633b3"
    },
    {
      "p": "float64",
      "mode": "mixed",
      "edges": 12663,
      "row_unique": 12513,
      "global_forced": 12552,
      "globally_ambiguous": 36,
      "graph_sha": "5ba60b721742077d6e4c855199927f2b96abe539203a7d69139bae78c5063b62"
    }
  ],
  "pair": {
    "slot": 8354,
    "catalog": [
      [
        9857,
        [
          "5897472856047977472",
          "",
          "",
          "2MASS J14305887-5406051",
          ""
        ]
      ],
      [
        9858,
        [
          "5897472856047977856",
          "291040350",
          "",
          "2MASS J14305887-5406051",
          ""
        ]
      ]
    ],
    "observations": [
      [
        7971,
        [
          "5897472856047977472",
          [
            "291040350",
            null,
            "2MASS J14305887-5406051",
            null
          ]
        ],
        [
          9858
        ],
        9858,
        true
      ],
      [
        8354,
        [
          "5897472856047977472",
          [
            null,
            null,
            "2MASS J14305887-5406051",
            null
          ]
        ],
        [
          9857,
          9858
        ],
        9857,
        true
      ]
    ]
  },
  "direct": {
    "rounded": [
      "5897472856047977472",
      "5897472856047977472"
    ],
    "validMatchings": [
      [
        1,
        0
      ]
    ],
    "negativeGraph": [
      [
        1
      ],
      [
        1
      ]
    ],
    "negativeMatches": 0
  }
}
```
