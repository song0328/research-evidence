# Exact primary cost, with separate secondary quality

Use ITC2007 curriculum-based track 3 original hard constraints: fixed number of lectures for each course; no unavailable period; no shared course, teacher or curriculum simultaneous; one lecture per room-period. Room capacity is a soft penalty in this track. A placement is a (course,room,period) triple with zero-based period day×periods_per_day+timeslot. Cost of a new feasible plan is the number of original triples omitted. The hypothetical request selects a course and originally unused available period with the largest number of incumbent same-period teacher/curriculum conflicts (lexicographic tie); ban its earliest original period and require its new period. This does not assert any live institution request.

Let F comprise the banned old triple and every original conflicting triple at the target period. All feasible repairs must omit F. If a replacement for precisely those omissions is feasible, its cost |F| meets the lower bound. Otherwise, additional original omissions E are necessary. For each course in F, calculate for each allowed replacement period the set of original retained conflicting lectures outside F which would have to be removed. Under a cost cap |F|+k, the union of these blocker sets must be contained in an E of size≤k. Enumerate every E of size 0,...,k and seek one compatible period choice for every F deficit, ignoring rooms and additional E deficits (a necessary relaxation). If no such choices, eliminate E. For each remaining E, reinsert all missing course lecture counts from F∪E while respecting availability, course/teacher/curriculum conflicts, target ban and required period and per-period room count. Retained triples fix occupied rooms; every new compatible lecture in a period can take any unused room because no additional hard room constraints. Thus this finite timing search is exact for the track. A failed relaxed set cannot contain a real plan; a successful relaxation alone is not a feasible repair. Retaining all sequences includes every actual repair; re-insertion of an omitted triple is allowed, so no false exclusion. A budget stop yields no exclusion.

Data: original benchmark definitions and stored solutions at commit 1722616f834e5a5d0faffa25e99ef3a9def922e0 in linked public repository, datasets/comp01.ctt and comp02.ctt, results/races/comp01.ctt.sol and comp02.ctt.sol. The comp01 instance has 30 courses, 6 rooms, 14 curricula, 160 original triples. Request c0066 p1→p2. F size5; exact replacements supplied as numeric certificate. Their feasibility proves optimum5. Comp02 82 courses,16 rooms,70 curricula,283 original triples. Request c0279 p12→p1. Forced six; E from 277 remaining original triples. To rule out at most8 omissions, scan 1+277+38226=38504 sets, yielding 15 surviving pair masks in the necessary relaxed period search and no actual feasible completion when additional deficits and rooms included. Full independent replay against freshly read public input and solutions independently selects both requests, validates original hard constraints, reproduces all 15 pairs and checks a cost9 replacement. This proves lower9 and upper9 without trusting MILP status. Specific F, all 15 surviving E masks, and both feasible witness replacements are attached. To reproduce, for each E construct retained course sets and occupancy by period; each deficit has domain of available periods not containing retained conflicting courses and (if appropriate) required or banned target. Enumerate deficit choices in any deterministic order, rejecting pair conflicts and exceeding room count for full search. Every surviving complete timing assignment would be feasible by picking distinct unused rooms per period.

Direct HiGHS formulation agrees (5,076 and 24,576 binaries in recorded implementation); no universal speed claim. Original comp01 soft score5 vs cost-optimal witness45. Comp02 original36 vs direct cost9 witness376, same omitted-set heuristic refinement114. Neither secondary score is certified optimal or preserves original quality. Source-specific scheduling only; actual institutional changes would require additional policies and review. Prior minimum perturbation literature already develops this problem class.

## Scope and sources

Hypothetical benchmark edits only. Room capacity is soft in the original track; secondary quality is heuristic and no real university deployment or general speed claim.

Primary public source: https://github.com/Docheinstein/itc2007-cct/tree/1722616f834e5a5d0faffa25e99ef3a9def922e0

Closest prior: https://doi.org/10.1007/11593577_8 — Established minimal perturbation course timetabling; two fixed benchmark edit certificates.

Public benchmark links and compact source-derived placement certificates only; no whole source datasets or solver code republished.

## Numerical certificate

```json
{
  "sources": [
    {
      "name": "comp01",
      "sha256": {
        "instance": "916ed31b48e8c0b58d923817c5d5ebae52434ee5dfd9fa0f5931cee41dd1939b",
        "solution": "8260bf276fccd864df04e1282a469d8c5d7decc4aecc98ecdd20a9f2b4f9a9dd"
      }
    },
    {
      "name": "comp02",
      "sha256": {
        "instance": "fe9c4b257fd4a0bdcaa89f56798c172aadeca122437af91902e3950f677e764f",
        "solution": "c97ebd0550ed0f90fbc34c9f38607b4d95847f217611694eead44980158f5d4f"
      }
    }
  ],
  "forced": [
    {
      "name": "comp01",
      "forced": [
        [
          "c0024",
          "C",
          2
        ],
        [
          "c0062",
          "G",
          2
        ],
        [
          "c0063",
          "F",
          2
        ],
        [
          "c0066",
          "G",
          1
        ],
        [
          "c0070",
          "E",
          2
        ]
      ]
    },
    {
      "name": "comp02",
      "forced": [
        [
          "c0074",
          "50",
          1
        ],
        [
          "c0467",
          "31",
          1
        ],
        [
          "c0238",
          "D",
          1
        ],
        [
          "c0279",
          "F",
          12
        ],
        [
          "c0386",
          "A",
          1
        ],
        [
          "c0336",
          "DS2",
          1
        ]
      ]
    }
  ],
  "survivors": [
    [
      [
        "c0480",
        "F",
        0
      ],
      [
        "c0386",
        "A",
        6
      ]
    ],
    [
      [
        "c0480",
        "F",
        0
      ],
      [
        "c0386",
        "A",
        17
      ]
    ],
    [
      [
        "c0480",
        "F",
        0
      ],
      [
        "c0638",
        "A",
        21
      ]
    ],
    [
      [
        "c0480",
        "F",
        0
      ],
      [
        "c0638",
        "A",
        20
      ]
    ],
    [
      [
        "c0480",
        "F",
        0
      ],
      [
        "c0638",
        "A",
        5
      ]
    ],
    [
      [
        "c0386",
        "A",
        6
      ],
      [
        "c0336",
        "DS2",
        2
      ]
    ],
    [
      [
        "c0386",
        "A",
        6
      ],
      [
        "c0336",
        "DS2",
        5
      ]
    ],
    [
      [
        "c0386",
        "A",
        17
      ],
      [
        "c0336",
        "DS2",
        2
      ]
    ],
    [
      [
        "c0386",
        "A",
        17
      ],
      [
        "c0336",
        "DS2",
        5
      ]
    ],
    [
      [
        "c0638",
        "A",
        21
      ],
      [
        "c0336",
        "DS2",
        2
      ]
    ],
    [
      [
        "c0638",
        "A",
        21
      ],
      [
        "c0336",
        "DS2",
        5
      ]
    ],
    [
      [
        "c0638",
        "A",
        20
      ],
      [
        "c0336",
        "DS2",
        2
      ]
    ],
    [
      [
        "c0638",
        "A",
        20
      ],
      [
        "c0336",
        "DS2",
        5
      ]
    ],
    [
      [
        "c0638",
        "A",
        5
      ],
      [
        "c0336",
        "DS2",
        2
      ]
    ],
    [
      [
        "c0638",
        "A",
        5
      ],
      [
        "c0336",
        "DS2",
        5
      ]
    ]
  ],
  "witness": [
    {
      "name": "comp01",
      "removed": [
        [
          "c0024",
          "C",
          2
        ],
        [
          "c0062",
          "G",
          2
        ],
        [
          "c0063",
          "F",
          2
        ],
        [
          "c0066",
          "G",
          1
        ],
        [
          "c0070",
          "E",
          2
        ]
      ],
      "added": [
        [
          "c0024",
          "F",
          11
        ],
        [
          "c0062",
          "G",
          1
        ],
        [
          "c0063",
          "G",
          11
        ],
        [
          "c0066",
          "G",
          2
        ],
        [
          "c0070",
          "E",
          3
        ]
      ],
      "cost": 5,
      "soft": {
        "capacity": 29,
        "min_days": 5,
        "stability": 3,
        "compactness": 8,
        "total": 45
      },
      "old_soft": {
        "capacity": 4,
        "min_days": 0,
        "stability": 1,
        "compactness": 0,
        "total": 5
      }
    },
    {
      "name": "comp02",
      "removed": [
        [
          "c0074",
          "50",
          1
        ],
        [
          "c0193",
          "DS1",
          9
        ],
        [
          "c0238",
          "D",
          1
        ],
        [
          "c0279",
          "F",
          12
        ],
        [
          "c0336",
          "DS2",
          1
        ],
        [
          "c0386",
          "A",
          1
        ],
        [
          "c0467",
          "31",
          1
        ],
        [
          "c0480",
          "F",
          0
        ],
        [
          "c0638",
          "A",
          5
        ]
      ],
      "added": [
        [
          "c0074",
          "50",
          2
        ],
        [
          "c0193",
          "A",
          10
        ],
        [
          "c0238",
          "G",
          6
        ],
        [
          "c0279",
          "A",
          1
        ],
        [
          "c0336",
          "D",
          0
        ],
        [
          "c0386",
          "A",
          5
        ],
        [
          "c0467",
          "F",
          0
        ],
        [
          "c0480",
          "G",
          9
        ],
        [
          "c0638",
          "L",
          9
        ]
      ],
      "cost": 9,
      "soft": {
        "capacity": 0,
        "min_days": 15,
        "stability": 7,
        "compactness": 92,
        "total": 114
      },
      "old_soft": {
        "capacity": 0,
        "min_days": 10,
        "stability": 0,
        "compactness": 26,
        "total": 36
      }
    }
  ]
}
```
