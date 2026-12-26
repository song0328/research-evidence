# A necessary local support screen certifies only a fixed finite proof search

Freeze finite fact list F with a deterministic order, an ordered list of candidate roots, each root's term pattern, premises p_1,...,p_k, and already-bound substitution σ from matching its conclusion. Each support assignment is an ordered tuple of fact matches plus an extension of σ that satisfies every individual pattern, with consistent substitutions. For each premise, define R_i(σ) as all fact matches respecting σ. If any R_i is empty, no tuple can survive the natural join ⋈_i R_i, independently of any subsequent proof builder, distinct variable test or limits. Therefore skipping precisely such a root removes zero complete support assignments, preserves all feasible tuples and their original order on other roots, and does not alter first-eight support assignment cap. A nonempty R_i for each i is only necessary: p_1 can force x=0 while p_2 forces x=1, so the join can be empty. Do not regard absence of a proof in this class as theorem nonprovability.

A reference checker independently traverses the term tree: if a pattern variable has a binding, require equality; if unbound, bind to this term; if constructor require same symbol, arity, and recursively match children with shared bindings. For a claimed screen exclusion, enumerate every fact in the original view with a fresh copy of σ and confirm the specified premise fails on each. This establishes empty R_i without trusting the optimized matcher. A canonical cached pattern table can normalize variable names by first occurrence and index the values by normalized variable positions. A posting-list implementation chooses the shortest posting among bound keys, preserving original row order, then checks all other bound keys. This enumerates exactly the same rows as a full scan. Filter may check premises in another order to discover emptiness faster, but surviving join enumeration keeps original order. The screen does not remove premises or modify accepted proof objects.

Recorded frozen experiment: S16 Metamath set.mm commit 44f25a2e2deed9337e7afb9929298a53b4f4a51c, SHA256 7a1063472c964a3a62d5b6e2befbf8d7da2c65a16589260ffe7d959ccc0131c5 (28,882,510 bytes); S22 label exclusion e7f5926e1838526756f5e38ef0e293ed16f44ddf SHA256 fc40800645bc6fd79bcf2a838a3d9d7e3600612b58899f8f46bf7b50c8ab2e4e; S24 statement-only 495212ad20ff89f8e26d8a49a105f673aedf32ca SHA256 eace09349e604171d6b2a3d83bafd8cb39d3696d9427b5db5144b8bf5088ff37. Select new provable S24 labels absent S22, whose statements and essential hypotheses parse in S16 grammar, variables known, canonical formula and premise list absent in S16. Counts3342/1815/1425. Sort by SHA256("fable-premise-S24-20261223-v1|"+label), select first six uniformly, then first six unused requiring outer implication and a same-context or nested context-and-guard premise (421 eligible). Targets and public statement frames in the numeric certificate; no future proof tokens used.

Method: initialize raw facts from target hypotheses; when target has context, add context identity, extract matching contextual hypotheses or lift them, then iteratively use conjunction projection and modus ponens for at most four rounds and 160 facts. Use the same S16 candidate root library, exact root matching and structural feature index (constructor/path depth≤3), ordered by decreasing feature count then label. Deterministic round-robin FULL target, INNER context conclusion, and IMP implication-consequent candidates; IMP also requires flattened antecedent. Enumerate only first eight compatible support assignments per root, exact proof construction and distinct-variable requirements unchanged, allow bounded internalization of source proof with limits 6000 expansion nodes and depth45. All four modes same candidate set, same order, same caps. Charge explicit pattern matches, rule/unification calls, row compatibility checks and posting probes; posting writes and shadow-audit comparisons separate. Modes: direct nested scan, canonical row cache, posting index, and screen (posting plus emptiness test before ordered join). Per-target traces and event/status values supplied. This is a report of the frozen implementation; reproducing its exact event counts requires an equivalent runner with identical bookkeeping, not merely the lemma above.

Under 20,000 charged events, each direct mode completes 2/12; screened 12/12; proofs zero in all. Naive, cache, index, screen events216136/214568/215805/60471, a 72.02% count decrease against naïve, not runtime guarantee. Independent root ran all48 mode-target instances and compared all event/status/trace fields; shadow matcher independently verified 18,696 excluded roots with 142,754 raw fact comparisons, zero mismatch. Ten incomplete reference cases then rerun at 200,000 cap, only two further complete (lvecring and 3cubeslem3r) and eight budget-stop, all no proof. Four completed reference cases have identical full traces with screen; strongest completed per-case sum162974→17590. Remaining eight reference traces incomplete, so no claim of equality of their full execution. No theorem-count or global ATP performance gain; prior join filtering established. Actual holdout has no generated proof to kernel-check. No causal or priority claim.

## Scope and sources

Only the specified fixed root/fact/premise-order search; no theorem nonprovability, proof-count gain, ATP speed or causal claim. Exact experimental runner not included in this public mathematical note.

Primary public source: https://github.com/metamath/set.mm/tree/495212ad20ff89f8e26d8a49a105f673aedf32ca

Closest prior: https://www.vldb.org/dblp/db/conf/vldb/Yannakakis81.html — Known relational join filtering; proof-search safe pruning is a scoped application; event accounting implementation dependent.

Original reasoning and numerical facts only; link underlying public source, no raw third-party source or private program redistribution.

## Numerical certificate

```json
{
  "selectionCounts": {
    "new": 3342,
    "parse": 1815,
    "newcanon": 1425,
    "scope_eligible_after_uniform": 421
  },
  "selected": [
    {
      "stratum": "uniform",
      "rank_hash": "0006a7616d6136579732a5c1f6d797b0ea60236edfe3572eca1c1e3d9850ed1a",
      "target": {
        "label": "dfwppr",
        "concl": [
          "wi",
          [
            "wa",
            [
              "wcel",
              "N",
              [
                "cn"
              ]
            ],
            [
              "wcel",
              "X",
              [
                "cn"
              ]
            ]
          ],
          [
            "wb",
            [
              "wceq",
              [
                "co",
                [
                  "co",
                  "N",
                  "X",
                  [
                    "cexp"
                  ]
                ],
                "X",
                [
                  "cmo"
                ]
              ],
              [
                "co",
                "N",
                "X",
                [
                  "cmo"
                ]
              ]
            ],
            [
              "wbr",
              "X",
              [
                "co",
                [
                  "co",
                  "N",
                  "X",
                  [
                    "cexp"
                  ]
                ],
                "N",
                [
                  "cmin"
                ]
              ],
              [
                "cdivides"
              ]
            ]
          ]
        ],
        "hyps": [],
        "dv": []
      }
    },
    {
      "stratum": "uniform",
      "rank_hash": "00152b35465381e6f7e36a4b4b74ed8cb83882080a2d96b4628ed8975785bdd4",
      "target": {
        "label": "dvdstrd",
        "concl": [
          "wi",
          "ph",
          [
            "wbr",
            "K",
            "N",
            [
              "cdivides"
            ]
          ]
        ],
        "hyps": [
          [
            "wi",
            "ph",
            [
              "wcel",
              "K",
              [
                "cz"
              ]
            ]
          ],
          [
            "wi",
            "ph",
            [
              "wcel",
              "M",
              [
                "cz"
              ]
            ]
          ],
          [
            "wi",
            "ph",
            [
              "wcel",
              "N",
              [
                "cz"
              ]
            ]
          ],
          [
            "wi",
            "ph",
            [
              "wbr",
              "K",
              "M",
              [
                "cdivides"
              ]
            ]
          ],
          [
            "wi",
            "ph",
            [
              "wbr",
              "M",
              "N",
              [
                "cdivides"
              ]
            ]
          ]
        ],
        "dv": []
      }
    },
    {
      "stratum": "uniform",
      "rank_hash": "0035c383e1573fe227cfc30d266e89075db613d957a0fa99aa74d4beddab7396",
      "target": {
        "label": "readdid2",
        "concl": [
          "wi",
          [
            "wcel",
            "A",
            [
              "cr"
            ]
          ],
          [
            "wceq",
            [
              "co",
              [
                "cc0"
              ],
              "A",
              [
                "caddc"
              ]
            ],
            "A"
          ]
        ],
        "hyps": [],
        "dv": []
      }
    },
    {
      "stratum": "uniform",
      "rank_hash": "006b51efba819f4a298eb63cfa1cbfe42bbd0db50771eea0414fd3dc21ad63ba",
      "target": {
        "label": "lvecring",
        "concl": [
          "wi",
          [
            "wcel",
            "W",
            [
              "clvec"
            ]
          ],
          [
            "wcel",
            "F",
            [
              "crg"
            ]
          ]
        ],
        "hyps": [
          [
            "wceq",
            "F",
            [
              "cfv",
              "W",
              [
                "csca"
              ]
            ]
          ]
        ],
        "dv": []
      }
    },
    {
      "stratum": "uniform",
      "rank_hash": "0080193cdeb972075312516e5ed4b6783cb23da2b6e6baf9508499a7fac246d9",
      "target": {
        "label": "qsxpid",
        "concl": [
          "wi",
          [
            "wne",
            "A",
            [
              "c0"
            ]
          ],
          [
            "wceq",
            [
              "cqs",
              "A",
              [
                "cxp",
                "A",
                "A"
              ]
            ],
            [
              "csn",
              "A"
            ]
          ]
        ],
        "hyps": [],
        "dv": []
      }
    },
    {
      "stratum": "uniform",
      "rank_hash": "00942891301301f51cde0cc7ab5944b1d32fa77c527cee1ca15a9db6f8a0b60c",
      "target": {
        "label": "snmapen",
        "concl": [
          "wi",
          [
            "wa",
            [
              "wcel",
              "A",
              "V"
            ],
            [
              "wcel",
              "B",
              "W"
            ]
          ],
          [
            "wbr",
            [
              "co",
              [
                "csn",
                "A"
              ],
              "B",
              [
                "cmap"
              ]
            ],
            [
              "csn",
              "A"
            ],
            [
              "cen"
            ]
          ]
        ],
        "hyps": [],
        "dv": []
      }
    },
    {
      "stratum": "scope",
      "rank_hash": "0163d990d150d189a323b1cebdf2eaa397d26c855f1685370922853f79ac1d6c",
      "target": {
        "label": "lsmsnidl",
        "concl": [
          "wi",
          "ph",
          [
            "wcel",
            [
              "co",
              "B",
              [
                "csn",
                "X"
              ],
              ".X."
            ],
            [
              "cfv",
              "R",
              [
                "clpidl"
              ]
            ]
          ]
        ],
        "hyps": [
          [
            "wceq",
            "B",
            [
              "cfv",
              "R",
              [
                "cbs"
              ]
            ]
          ],
          [
            "wceq",
            "G",
            [
              "cfv",
              "R",
              [
                "cmgp"
              ]
            ]
          ],
          [
            "wceq",
            ".X.",
            [
              "cfv",
              "G",
              [
                "clsm"
              ]
            ]
          ],
          [
            "wceq",
            "K",
            [
              "cfv",
              "R",
              [
                "crsp"
              ]
            ]
          ],
          [
            "wi",
            "ph",
            [
              "wcel",
              "R",
              [
                "crg"
              ]
            ]
          ],
          [
            "wi",
            "ph",
            [
              "wcel",
              "X",
              "B"
            ]
          ]
        ],
        "dv": []
      }
    },
    {
      "stratum": "scope",
      "rank_hash": "020b6ce304edb20f833f82617df09319e359457d0a31eb5803d2d7b6942c5c01",
      "target": {
        "label": "fnimatp",
        "concl": [
          "wi",
          "ph",
          [
            "wceq",
            [
              "cima",
              "F",
              [
                "ctp",
                "A",
                "B",
                "C"
              ]
            ],
            [
              "ctp",
              [
                "cfv",
                "A",
                "F"
              ],
              [
                "cfv",
                "B",
                "F"
              ],
              [
                "cfv",
                "C",
                "F"
              ]
            ]
          ]
        ],
        "hyps": [
          [
            "wi",
            "ph",
            [
              "wfn",
              "F",
              "D"
            ]
          ],
          [
            "wi",
            "ph",
            [
              "wcel",
              "A",
              "D"
            ]
          ],
          [
            "wi",
            "ph",
            [
              "wcel",
              "B",
              "D"
            ]
          ],
          [
            "wi",
            "ph",
            [
              "wcel",
              "C",
              "D"
            ]
          ]
        ],
        "dv": []
      }
    },
    {
      "stratum": "scope",
      "rank_hash": "023f587535162e0be7177f7e1965d0b6ff347a5ca2cfd4009313e57e4d5b8cd9",
      "target": {
        "label": "gsumsubg",
        "concl": [
          "wi",
          "ph",
          [
            "wceq",
            [
              "co",
              "G",
              "F",
              [
                "cgsu"
              ]
            ],
            [
              "co",
              "H",
              "F",
              [
                "cgsu"
              ]
            ]
          ]
        ],
        "hyps": [
          [
            "wceq",
            "H",
            [
              "co",
              "G",
              "B",
              [
                "cress"
              ]
            ]
          ],
          [
            "wi",
            "ph",
            [
              "wcel",
              "A",
              "V"
            ]
          ],
          [
            "wi",
            "ph",
            [
              "wf",
              "A",
              "B",
              "F"
            ]
          ],
          [
            "wi",
            "ph",
            [
              "wcel",
              "B",
              [
                "cfv",
                "G",
                [
                  "csubg"
                ]
              ]
            ]
          ]
        ],
        "dv": []
      }
    },
    {
      "stratum": "scope",
      "rank_hash": "0248cb018472c25eace9187285078614e693bbb97984db0a0e4b1b2225a270cc",
      "target": {
        "label": "pmtrcnelor",
        "concl": [
          "wi",
          "ph",
          [
            "wo",
            [
              "wceq",
              "A",
              [
                "cdif",
                "E",
                [
                  "cpr",
                  "I",
                  "J"
                ]
              ]
            ],
            [
              "wceq",
              "A",
              [
                "cdif",
                "E",
                [
                  "csn",
                  "I"
                ]
              ]
            ]
          ]
        ],
        "hyps": [
          [
            "wceq",
            "S",
            [
              "cfv",
              "D",
              [
                "csymg"
              ]
            ]
          ],
          [
            "wceq",
            "T",
            [
              "cfv",
              "D",
              [
                "cpmtr"
              ]
            ]
          ],
          [
            "wceq",
            "B",
            [
              "cfv",
              "S",
              [
                "cbs"
              ]
            ]
          ],
          [
            "wceq",
            "J",
            [
              "cfv",
              "I",
              "F"
            ]
          ],
          [
            "wi",
            "ph",
            [
              "wcel",
              "D",
              "V"
            ]
          ],
          [
            "wi",
            "ph",
            [
              "wcel",
              "F",
              "B"
            ]
          ],
          [
            "wi",
            "ph",
            [
              "wcel",
              "I",
              [
                "cdm",
                [
                  "cdif",
                  "F",
                  [
                    "cid"
                  ]
                ]
              ]
            ]
          ],
          [
            "wceq",
            "E",
            [
              "cdm",
              [
                "cdif",
                "F",
                [
                  "cid"
                ]
              ]
            ]
          ],
          [
            "wceq",
            "A",
            [
              "cdm",
              [
                "cdif",
                [
                  "ccom",
                  [
                    "cfv",
                    [
                      "cpr",
                      "I",
                      "J"
                    ],
                    "T"
                  ],
                  "F"
                ],
                [
                  "cid"
                ]
              ]
            ]
          ]
        ],
        "dv": []
      }
    },
    {
      "stratum": "scope",
      "rank_hash": "03177398191a9a1e8bb7effc8cdc6b4e6f48b70ea3868f03a79be17832718ffd",
      "target": {
        "label": "3cubeslem3r",
        "concl": [
          "wi",
          "ph",
          [
            "wceq",
            [
              "co",
              [
                "co",
                [
                  "co",
                  [
                    "co",
                    [
                      "co",
                      [
                        "co",
                        [
                          "c3"
                        ],
                        [
                          "c3"
                        ],
                        [
                          "cexp"
                        ]
                      ],
                      [
                        "co",
                        "A",
                        [
                          "c3"
                        ],
                        [
                          "cexp"
                        ]
                      ],
                      [
                        "cmul"
                      ]
                    ],
                    [
                      "c1"
                    ],
                    [
                      "cmin"
                    ]
                  ],
                  [
                    "c3"
                  ],
                  [
                    "cexp"
                  ]
                ],
                [
                  "co",
                  [
                    "co",
                    [
                      "co",
                      [
                        "cneg",
                        [
                          "co",
                          [
                            "co",
                            [
                              "c3"
                            ],
                            [
                              "c3"
                            ],
                            [
                              "cexp"
                            ]
                          ],
                          [
                            "co",
                            "A",
                            [
                              "c3"
                            ],
                            [
                              "cexp"
                            ]
                          ],
                          [
                            "cmul"
                          ]
                        ]
                      ],
                      [
                        "co",
                        [
                          "co",
                          [
                            "c3"
                          ],
                          [
                            "c2"
                          ],
                          [
                            "cexp"
                          ]
                        ],
                        "A",
                        [
                          "cmul"
                        ]
                      ],
                      [
                        "caddc"
                      ]
                    ],
                    [
                      "c1"
                    ],
                    [
                      "caddc"
                    ]
                  ],
                  [
                    "c3"
                  ],
                  [
                    "cexp"
                  ]
                ],
                [
                  "caddc"
                ]
              ],
              [
                "co",
                [
                  "co",
                  [
                    "co",
                    [
                      "co",
                      [
                        "c3"
                      ],
                      [
                        "c3"
                      ],
                      [
                        "cexp"
                      ]
                    ],
                    [
                      "co",
                      "A",
                      [
                        "c2"
                      ],
                      [
                        "cexp"
                      ]
                    ],
                    [
                      "cmul"
                    ]
                  ],
                  [
                    "co",
                    [
                      "co",
                      [
                        "c3"
                      ],
                      [
                        "c2"
                      ],
                      [
                        "cexp"
                      ]
                    ],
                    "A",
                    [
                      "cmul"
                    ]
                  ],
                  [
                    "caddc"
                  ]
                ],
                [
                  "c3"
                ],
                [
                  "cexp"
                ]
              ],
              [
                "caddc"
              ]
            ],
            [
              "co",
              [
                "co",
                [
                  "co",
                  "A",
                  [
                    "c7"
                  ],
                  [
                    "cexp"
                  ]
                ],
                [
                  "co",
                  [
                    "c3"
                  ],
                  [
                    "c9"
                  ],
                  [
                    "cexp"
                  ]
                ],
                [
                  "cmul"
                ]
              ],
              [
                "co",
                [
                  "co",
                  [
                    "co",
                    "A",
                    [
                      "c6"
                    ],
                    [
                      "cexp"
                    ]
                  ],
                  [
                    "co",
                    [
                      "c3"
                    ],
                    [
                      "c9"
                    ],
                    [
                      "cexp"
                    ]
                  ],
                  [
                    "cmul"
                  ]
                ],
                [
                  "co",
                  [
                    "co",
                    [
                      "co",
                      "A",
                      [
                        "c5"
                      ],
                      [
                        "cexp"
                      ]
                    ],
                    [
                      "co",
                      [
                        "co",
                        [
                          "c3"
                        ],
                        [
                          "c8"
                        ],
                        [
                          "cexp"
                        ]
                      ],
                      [
                        "co",
                        [
                          "c3"
                        ],
                        [
                          "c8"
                        ],
                        [
                          "cexp"
                        ]
                      ],
                      [
                        "caddc"
                      ]
                    ],
                    [
                      "cmul"
                    ]
                  ],
                  [
                    "co",
                    [
                      "co",
                      [
                        "co",
                        "A",
                        [
                          "c4"
                        ],
                        [
                          "cexp"
                        ]
                      ],
                      [
                        "co",
                        [
                          "co",
                          [
                            "co",
                            [
                              "c3"
                            ],
                            [
                              "c7"
                            ],
                            [
                              "cexp"
                            ]
                          ],
                          [
                            "c2"
                          ],
                          [
                            "cmul"
                          ]
                        ],
                        [
                          "co",
                          [
                            "c3"
                          ],
                          [
                            "c6"
                          ],
                          [
                            "cexp"
                          ]
                        ],
                        [
                          "caddc"
                        ]
                      ],
                      [
                        "cmul"
                      ]
                    ],
                    [
                      "co",
                      [
                        "co",
                        [
                          "co",
                          "A",
                          [
                            "c3"
                          ],
                          [
                            "cexp"
                          ]
                        ],
                        [
                          "co",
                          [
                            "co",
                            [
                              "c3"
                            ],
                            [
                              "c6"
                            ],
                            [
                              "cexp"
                            ]
                          ],
                          [
                            "co",
                            [
                              "c3"
                            ],
                            [
                              "c6"
                            ],
                            [
                              "cexp"
                            ]
                          ],
                          [
                            "caddc"
                          ]
                        ],
                        [
                          "cmul"
                        ]
                      ],
                      [
                        "co",
                        [
                          "co",
                          [
                            "co",
                            "A",
                            [
                              "c2"
                            ],
                            [
                              "cexp"
                            ]
                          ],
                          [
                            "co",
                            [
                              "c3"
                            ],
                            [
                              "c5"
                            ],
                            [
                              "cexp"
                            ]
                          ],
                          [
                            "cmul"
                          ]
                        ],
                        [
                          "co",
                          "A",
                          [
                            "co",
                            [
                              "c3"
                            ],
                            [
                              "c3"
                            ],
                            [
                              "cexp"
                            ]
                          ],
                          [
                            "cmul"
                          ]
                        ],
                        [
                          "caddc"
                        ]
                      ],
                      [
                        "caddc"
                      ]
                    ],
                    [
                      "caddc"
                    ]
                  ],
                  [
                    "caddc"
                  ]
                ],
                [
                  "caddc"
                ]
              ],
              [
                "caddc"
              ]
            ]
          ]
        ],
        "hyps": [
          [
            "wi",
            "ph",
            [
              "wcel",
              "A",
              [
                "cq"
              ]
            ]
          ]
        ],
        "dv": []
      }
    },
    {
      "stratum": "scope",
      "rank_hash": "0320fc7fbf17f7b6cf90c5ef638996c0ba799d81fb87e223ec994fbe87742ba3",
      "target": {
        "label": "fltnlta",
        "concl": [
          "wi",
          "ph",
          [
            "wbr",
            "N",
            "A",
            [
              "clt"
            ]
          ]
        ],
        "hyps": [
          [
            "wi",
            "ph",
            [
              "wcel",
              "A",
              [
                "cn"
              ]
            ]
          ],
          [
            "wi",
            "ph",
            [
              "wcel",
              "B",
              [
                "cn"
              ]
            ]
          ],
          [
            "wi",
            "ph",
            [
              "wcel",
              "C",
              [
                "cn"
              ]
            ]
          ],
          [
            "wi",
            "ph",
            [
              "wcel",
              "N",
              [
                "cfv",
                [
                  "c3"
                ],
                [
                  "cuz"
                ]
              ]
            ]
          ],
          [
            "wi",
            "ph",
            [
              "wceq",
              [
                "co",
                [
                  "co",
                  "A",
                  "N",
                  [
                    "cexp"
                  ]
                ],
                [
                  "co",
                  "B",
                  "N",
                  [
                    "cexp"
                  ]
                ],
                [
                  "caddc"
                ]
              ],
              [
                "co",
                "C",
                "N",
                [
                  "cexp"
                ]
              ]
            ]
          ],
          [
            "wi",
            "ph",
            [
              "wbr",
              "A",
              "B",
              [
                "clt"
              ]
            ]
          ]
        ],
        "dv": []
      }
    }
  ],
  "low": {
    "dfwppr": {
      "naive": {
        "status": "BUDGET",
        "events": 20000,
        "trace": "475791f570b9c880bcc3bd50cfff762755765f14cc98b442dbf2b3ac82d58829",
        "prunes": 0
      },
      "cache": {
        "status": "BUDGET",
        "events": 20000,
        "trace": "99d68c20db27f5c60618f20feb80d4dfe7833d8e196dc5d16edb9eefb4ecb225",
        "prunes": 0
      },
      "index": {
        "status": "BUDGET",
        "events": 20000,
        "trace": "f844de57fef6aa67a800015a5905f0a1502539bf396aec196c4e84832b67bd0c",
        "prunes": 0
      },
      "screen": {
        "status": "FAIL",
        "events": 4191,
        "trace": "97435669bc122d8e5f7b4d3cc93470283570ea3f56fe25ce29809e4cfa7108a7",
        "prunes": 1424
      }
    },
    "dvdstrd": {
      "naive": {
        "status": "BUDGET",
        "events": 20000,
        "trace": "ff84f3a510c87701e2abecda971582a9137c8742de4821a08922d8cd221cf717",
        "prunes": 0
      },
      "cache": {
        "status": "BUDGET",
        "events": 20000,
        "trace": "c2ee0d4c79dacbce992b0ac0d6c437cfaa2e61e85b929a5149810001aa32d6ad",
        "prunes": 0
      },
      "index": {
        "status": "BUDGET",
        "events": 20000,
        "trace": "c2ee0d4c79dacbce992b0ac0d6c437cfaa2e61e85b929a5149810001aa32d6ad",
        "prunes": 0
      },
      "screen": {
        "status": "FAIL",
        "events": 5124,
        "trace": "00ca11d0033368ca898c8f36918714d13e8d9ca784005abe9ef8cb5345492232",
        "prunes": 1392
      }
    },
    "readdid2": {
      "naive": {
        "status": "FAIL",
        "events": 8174,
        "trace": "b14af0e261f2254fa75af32bfa9075163634de1fd86838efe68b4b28a3f7cd2c",
        "prunes": 0
      },
      "cache": {
        "status": "FAIL",
        "events": 7377,
        "trace": "b14af0e261f2254fa75af32bfa9075163634de1fd86838efe68b4b28a3f7cd2c",
        "prunes": 0
      },
      "index": {
        "status": "FAIL",
        "events": 8023,
        "trace": "b14af0e261f2254fa75af32bfa9075163634de1fd86838efe68b4b28a3f7cd2c",
        "prunes": 0
      },
      "screen": {
        "status": "FAIL",
        "events": 4136,
        "trace": "b14af0e261f2254fa75af32bfa9075163634de1fd86838efe68b4b28a3f7cd2c",
        "prunes": 1698
      }
    },
    "lvecring": {
      "naive": {
        "status": "BUDGET",
        "events": 20000,
        "trace": "fa815f3f400eb4961c8117a5ff4032e4b2d56ee9ee1d141516abd69dd2e0dccb",
        "prunes": 0
      },
      "cache": {
        "status": "BUDGET",
        "events": 20000,
        "trace": "db289ce834a3c97616e9c2479c917a9cbc5c18c7c19c2006d7f95afd365be555",
        "prunes": 0
      },
      "index": {
        "status": "BUDGET",
        "events": 20000,
        "trace": "aa0fdc0cf1ab840583f6f0a25e5ef9c3995044ae8286a25376cd0851ad577ef9",
        "prunes": 0
      },
      "screen": {
        "status": "FAIL",
        "events": 4607,
        "trace": "3e24108b8b29aa1589dc40250d7c7127dcc3e5f01edd8bd45ed474b022d0880c",
        "prunes": 1681
      }
    },
    "qsxpid": {
      "naive": {
        "status": "FAIL",
        "events": 7962,
        "trace": "454ffec537b44e547d59088c172a2e1c006cd71856d6886f3d1ce33fd369d993",
        "prunes": 0
      },
      "cache": {
        "status": "FAIL",
        "events": 7191,
        "trace": "454ffec537b44e547d59088c172a2e1c006cd71856d6886f3d1ce33fd369d993",
        "prunes": 0
      },
      "index": {
        "status": "FAIL",
        "events": 7782,
        "trace": "454ffec537b44e547d59088c172a2e1c006cd71856d6886f3d1ce33fd369d993",
        "prunes": 0
      },
      "screen": {
        "status": "FAIL",
        "events": 3870,
        "trace": "454ffec537b44e547d59088c172a2e1c006cd71856d6886f3d1ce33fd369d993",
        "prunes": 1605
      }
    },
    "snmapen": {
      "naive": {
        "status": "BUDGET",
        "events": 20000,
        "trace": "53e1c455b8b54d18aa161a97643a5c32eeb70deb7686e093992435acf47d61d1",
        "prunes": 0
      },
      "cache": {
        "status": "BUDGET",
        "events": 20000,
        "trace": "03445a6aea61c0ebae0f4a3da12eb01cba9488ce60301f00f19916154e8d7872",
        "prunes": 0
      },
      "index": {
        "status": "BUDGET",
        "events": 20000,
        "trace": "9f5ad70dd446afd9f9d6e59db78d6037198b93993f21ea914cd2b3e168f3163e",
        "prunes": 0
      },
      "screen": {
        "status": "FAIL",
        "events": 4247,
        "trace": "50b82d8858446067f112f1ce314728ec7abdd9b0e6654de279d04035d7d203e5",
        "prunes": 1457
      }
    },
    "lsmsnidl": {
      "naive": {
        "status": "BUDGET",
        "events": 20000,
        "trace": "357f814af69a3bf9706dd9efcc03caa279e83f9e0fd0420a90df101ddb92b8c0",
        "prunes": 0
      },
      "cache": {
        "status": "BUDGET",
        "events": 20000,
        "trace": "18ae5e9a8fdbd4ee5f2e660c37d5308aa813bc066e5212def802abc592971b6f",
        "prunes": 0
      },
      "index": {
        "status": "BUDGET",
        "events": 20000,
        "trace": "18ae5e9a8fdbd4ee5f2e660c37d5308aa813bc066e5212def802abc592971b6f",
        "prunes": 0
      },
      "screen": {
        "status": "FAIL",
        "events": 6905,
        "trace": "a0a4e665292f6737f73cab64358c00ad8c7957809f914e5616de67384017b8fa",
        "prunes": 1795
      }
    },
    "fnimatp": {
      "naive": {
        "status": "BUDGET",
        "events": 20000,
        "trace": "6833801f6083055931606639e98196aba6cebca2e6f326bc7e984ff2bb1b84e2",
        "prunes": 0
      },
      "cache": {
        "status": "BUDGET",
        "events": 20000,
        "trace": "bb740c63470fcb1d3f6ff9270a1dedbca8a48e17beba46658c85affb1ca4cfe8",
        "prunes": 0
      },
      "index": {
        "status": "BUDGET",
        "events": 20000,
        "trace": "6833801f6083055931606639e98196aba6cebca2e6f326bc7e984ff2bb1b84e2",
        "prunes": 0
      },
      "screen": {
        "status": "FAIL",
        "events": 5396,
        "trace": "8abbca2438a69925f6b1b4a771d267fd3fe1905df3c1e839a9b156a501b4b82c",
        "prunes": 1603
      }
    },
    "gsumsubg": {
      "naive": {
        "status": "BUDGET",
        "events": 20000,
        "trace": "a2c1328c0a3e3346b993aa633ffad0d9ba2a76b9d324a7fc5cfb56a57dbbb91f",
        "prunes": 0
      },
      "cache": {
        "status": "BUDGET",
        "events": 20000,
        "trace": "fa8bfbc130dc555937e64fdb7552d1205116a0de7397cff990c8f2ca1d8efef4",
        "prunes": 0
      },
      "index": {
        "status": "BUDGET",
        "events": 20000,
        "trace": "a2c1328c0a3e3346b993aa633ffad0d9ba2a76b9d324a7fc5cfb56a57dbbb91f",
        "prunes": 0
      },
      "screen": {
        "status": "FAIL",
        "events": 5961,
        "trace": "f014a0748b493c05033e3cc147e2bef604d1c5b9863b16171d6c32f8f767b348",
        "prunes": 1682
      }
    },
    "pmtrcnelor": {
      "naive": {
        "status": "BUDGET",
        "events": 20000,
        "trace": "c7c22bfdda3fda0850505d1ac655067ea551788bd9f66c3d75c08522a8edfc39",
        "prunes": 0
      },
      "cache": {
        "status": "BUDGET",
        "events": 20000,
        "trace": "a965b09c678e417b9af3b30dfa27e2fb73c14af65a3da4f331e8946ea0af94b5",
        "prunes": 0
      },
      "index": {
        "status": "BUDGET",
        "events": 20000,
        "trace": "202d7311e0bdc83415fd8056c13590d13ebdc374031dabe16d2812b09140ed24",
        "prunes": 0
      },
      "screen": {
        "status": "FAIL",
        "events": 5776,
        "trace": "88bc0658b1d75dabf7e508d20ec141e5d2260d3371b7783da161b2a0ffbca048",
        "prunes": 1281
      }
    },
    "3cubeslem3r": {
      "naive": {
        "status": "BUDGET",
        "events": 20000,
        "trace": "9023e76b8b811f9a6c3c50495a8c83c0a46e81a2c2a6b7d1b55ec5191a5f7ce1",
        "prunes": 0
      },
      "cache": {
        "status": "BUDGET",
        "events": 20000,
        "trace": "4467b302c5a95a6ba9bfe23d01aed57f17a9095c97839547177b6f5c67aa19c0",
        "prunes": 0
      },
      "index": {
        "status": "BUDGET",
        "events": 20000,
        "trace": "681e04ab7754858a9814a6554d9b8b0bc93483600d83e03bfe1efc1eaa32c8ea",
        "prunes": 0
      },
      "screen": {
        "status": "FAIL",
        "events": 4977,
        "trace": "831fe26512a7d46ee3ea9509c17652994c69244ea9942bc225667b3d8feab9b7",
        "prunes": 1673
      }
    },
    "fltnlta": {
      "naive": {
        "status": "BUDGET",
        "events": 20000,
        "trace": "9f0c83d0cbb613cf30d7c3c9f606441c114ce8f2874081fff50733c54beff59f",
        "prunes": 0
      },
      "cache": {
        "status": "BUDGET",
        "events": 20000,
        "trace": "310c5b3ae7549463846e766aff32e2370320531c96cbe6d3ee561973ca85df0d",
        "prunes": 0
      },
      "index": {
        "status": "BUDGET",
        "events": 20000,
        "trace": "310c5b3ae7549463846e766aff32e2370320531c96cbe6d3ee561973ca85df0d",
        "prunes": 0
      },
      "screen": {
        "status": "FAIL",
        "events": 5281,
        "trace": "30a5b72a94857a9d306ffae4c0e63b395ffbcd4cf9a3469bffedeb172fc8ed37",
        "prunes": 1405
      }
    }
  },
  "high": {
    "dfwppr": {
      "naive": {
        "status": "BUDGET",
        "events": 200000,
        "trace": "28b914a83ff7dc4326473f93c2d4c66d95f89b277b1c4dd2f8e3ae15aed01a4d",
        "prunes": 0
      },
      "cache": {
        "status": "BUDGET",
        "events": 200000,
        "trace": "924f5eae0786bb414632b6611ee828c528bf53b8581fef9df5bee6d350d67814",
        "prunes": 0
      },
      "index": {
        "status": "BUDGET",
        "events": 200000,
        "trace": "616cbfe9034f5bbfb35b214bc97020542e87138b773b615abecab1e0d93f7086",
        "prunes": 0
      }
    },
    "dvdstrd": {
      "naive": {
        "status": "BUDGET",
        "events": 200000,
        "trace": "d0f98d4b04c0486aa1d94939287ab66747d302e57bd15983d3c01b5f2232ad92",
        "prunes": 0
      },
      "cache": {
        "status": "BUDGET",
        "events": 200000,
        "trace": "14ee660917be0bb7f4a9a8e89f4d37f471c13aa819d28eec9ee9a3c3eb1fbe44",
        "prunes": 0
      },
      "index": {
        "status": "BUDGET",
        "events": 200000,
        "trace": "f3786c795a5aa47e4ca89be36b7d1a4b74d5cd9cbf3794c00bef16411253ca38",
        "prunes": 0
      }
    },
    "lvecring": {
      "naive": {
        "status": "FAIL",
        "events": 130896,
        "trace": "3e24108b8b29aa1589dc40250d7c7127dcc3e5f01edd8bd45ed474b022d0880c",
        "prunes": 0
      },
      "cache": {
        "status": "FAIL",
        "events": 114559,
        "trace": "3e24108b8b29aa1589dc40250d7c7127dcc3e5f01edd8bd45ed474b022d0880c",
        "prunes": 0
      },
      "index": {
        "status": "FAIL",
        "events": 74444,
        "trace": "3e24108b8b29aa1589dc40250d7c7127dcc3e5f01edd8bd45ed474b022d0880c",
        "prunes": 0
      }
    },
    "snmapen": {
      "naive": {
        "status": "BUDGET",
        "events": 200000,
        "trace": "57338c1542ff64b8affb0f2adebd9ebdf5e2bef8cd0360ae172f9de613133eb2",
        "prunes": 0
      },
      "cache": {
        "status": "BUDGET",
        "events": 200000,
        "trace": "029b7019d9230ad2c3cf228a682566f30c5b9b8e040b4dc1fbc0b9821a813eb7",
        "prunes": 0
      },
      "index": {
        "status": "BUDGET",
        "events": 200000,
        "trace": "52bf956d1352f86d77a852e762a245d90391a6a9fdbc87c217d080211a6eda36",
        "prunes": 0
      }
    },
    "lsmsnidl": {
      "naive": {
        "status": "BUDGET",
        "events": 200000,
        "trace": "18ae5e9a8fdbd4ee5f2e660c37d5308aa813bc066e5212def802abc592971b6f",
        "prunes": 0
      },
      "cache": {
        "status": "BUDGET",
        "events": 200000,
        "trace": "77ca23c41a9158a57c4627e63c5f2d76eeb24c9a53f189727e441e4890ebb024",
        "prunes": 0
      },
      "index": {
        "status": "BUDGET",
        "events": 200000,
        "trace": "4e42d514db691aa26982069f62e5ff555abf53e96c200071f809cd08ece9f8d8",
        "prunes": 0
      }
    },
    "fnimatp": {
      "naive": {
        "status": "BUDGET",
        "events": 200000,
        "trace": "3c0d7ebc7f8e34f64c2f2496d23f89deefa3fb7b1409e418a93ea747e1707b6a",
        "prunes": 0
      },
      "cache": {
        "status": "BUDGET",
        "events": 200000,
        "trace": "80a98d467615eb10edb932c124277deb219bdf74a2a2c2be1b9e8f11e3b718ac",
        "prunes": 0
      },
      "index": {
        "status": "BUDGET",
        "events": 200000,
        "trace": "bf11f3eb3954ccd23f874b7560f36cd6e9ebbba289b90c3d2e65931aa03c06ae",
        "prunes": 0
      }
    },
    "gsumsubg": {
      "naive": {
        "status": "BUDGET",
        "events": 200000,
        "trace": "3adeb036f62772509fa35f831ae50b81ad410ddad1596a7abecdad3ec6a3eddf",
        "prunes": 0
      },
      "cache": {
        "status": "BUDGET",
        "events": 200000,
        "trace": "5362245e3dfe0fdc20cc5ebe811058c7aad3f4d3db9a6c91735c5bb80b1a9026",
        "prunes": 0
      },
      "index": {
        "status": "BUDGET",
        "events": 200000,
        "trace": "4f84b114cbfa982ccd90a1279f288c7a0f7a440c373d84b84285d7272da2cb21",
        "prunes": 0
      }
    },
    "pmtrcnelor": {
      "naive": {
        "status": "BUDGET",
        "events": 200000,
        "trace": "a965b09c678e417b9af3b30dfa27e2fb73c14af65a3da4f331e8946ea0af94b5",
        "prunes": 0
      },
      "cache": {
        "status": "BUDGET",
        "events": 200000,
        "trace": "c5b6c070324e68e832a846f45f24534e62b688bd0b7292c5cc48bbffb4a5b066",
        "prunes": 0
      },
      "index": {
        "status": "BUDGET",
        "events": 200000,
        "trace": "d52f335f505a6c326c32d92238d6abe3c1050c62110f7d47db7efba76de2f73c",
        "prunes": 0
      }
    },
    "3cubeslem3r": {
      "naive": {
        "status": "FAIL",
        "events": 130197,
        "trace": "831fe26512a7d46ee3ea9509c17652994c69244ea9942bc225667b3d8feab9b7",
        "prunes": 0
      },
      "cache": {
        "status": "FAIL",
        "events": 114502,
        "trace": "831fe26512a7d46ee3ea9509c17652994c69244ea9942bc225667b3d8feab9b7",
        "prunes": 0
      },
      "index": {
        "status": "FAIL",
        "events": 73962,
        "trace": "831fe26512a7d46ee3ea9509c17652994c69244ea9942bc225667b3d8feab9b7",
        "prunes": 0
      }
    },
    "fltnlta": {
      "naive": {
        "status": "BUDGET",
        "events": 200000,
        "trace": "310c5b3ae7549463846e766aff32e2370320531c96cbe6d3ee561973ca85df0d",
        "prunes": 0
      },
      "cache": {
        "status": "BUDGET",
        "events": 200000,
        "trace": "e78f0e4b791cb91272807d4220cb1e6b670c707e1f9e46569c2c8e0541fcb1ea",
        "prunes": 0
      },
      "index": {
        "status": "BUDGET",
        "events": 200000,
        "trace": "6f8645b3cd803e5c43be03322fbc031df7faa920a3cdea508c33977decd25454",
        "prunes": 0
      }
    }
  }
}
```
