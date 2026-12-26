# Two independently feasible job-shop plans whose union overloads a machine

This is a scoped benchmark application of established resource-window (energetic) reasoning, not a new general scheduling theorem or a factory trial. We use the original FT06 and LA01 instances from [OR-Library jobshop1.txt](https://people.brunel.ac.uk/~mastjjb/jeb/orlib/files/jobshop1.txt), named Fisher–Thompson and Lawrence in the original file. The additional order constraints and deadlines below are hypothetical. The known resource reasoning is described in [Baptiste and Le Pape, IJCAI 1995](https://ijcai.org/proceedings/1995/79) and [their constraint-based scheduling treatment](https://doi.org/10.1007/978-1-4615-1479-4); no priority claim.

Index operations from zero, in job-major order. An edge i→j means operation i must finish before j starts. Original job-order edges are always present. Each of the two added edge sets alone has a legal complete schedule including every ordinary single-machine no-overlap constraint. The start lists below are explicit certificates. When both added edge sets are combined, their precedence DAG is acyclic and has longest weighted path 68≤69 (FT06) or 822≤833 (LA01). However, for any deadline-feasible schedule, an operation's start is at least its precedence head and finish at most deadline minus its precedence tail. The following same-machine operations must fit in the stated interval; their summed durations exceed its length.

| Instance | Deadline | Machine | Interval | Operation, duration, earliest start, latest finish | Load > capacity |
|---|---:|---:|---|---|---|
| FT06 | 69 | 1 | [0,11] | (2,6,4,11), (18,5,0,8), (30,3,0,8) | 14 > 11 |
| LA01 | 833 | 0 | [719,833] | (34,93,719,833), (49,96,726,833) | 189 > 114 |

## Exact synthetic certificate data

Read the original benchmark section for machine/duration pairs; no copied benchmark dataset is needed.

```json
[
  {
    "instance": "ft06",
    "deadline": 69,
    "plans": [
      {
        "orders": [
          [
            14,
            32
          ],
          [
            32,
            4
          ],
          [
            4,
            9
          ],
          [
            9,
            27
          ],
          [
            27,
            23
          ]
        ],
        "starts": [
          5,
          6,
          11,
          17,
          27,
          58,
          3,
          15,
          20,
          30,
          42,
          52,
          0,
          6,
          10,
          18,
          27,
          30,
          20,
          37,
          42,
          47,
          50,
          58,
          6,
          17,
          41,
          46,
          52,
          56,
          0,
          3,
          18,
          27,
          37,
          41
        ]
      },
      {
        "orders": [
          [
            31,
            3
          ],
          [
            3,
            21
          ],
          [
            21,
            13
          ],
          [
            13,
            29
          ],
          [
            29,
            11
          ]
        ],
        "starts": [
          0,
          1,
          8,
          14,
          21,
          53,
          17,
          25,
          32,
          45,
          55,
          65,
          10,
          24,
          28,
          36,
          45,
          46,
          0,
          5,
          15,
          21,
          24,
          36,
          1,
          14,
          17,
          24,
          30,
          33,
          5,
          8,
          11,
          20,
          42,
          46
        ]
      }
    ],
    "overload": {
      "operations": [
        2,
        18,
        30
      ],
      "machine": 1,
      "interval": [
        0,
        11
      ]
    }
  },
  {
    "instance": "la01",
    "deadline": 833,
    "plans": [
      {
        "orders": [
          [
            35,
            26
          ],
          [
            26,
            13
          ],
          [
            13,
            22
          ],
          [
            22,
            47
          ],
          [
            47,
            18
          ],
          [
            18,
            8
          ],
          [
            8,
            44
          ],
          [
            44,
            33
          ],
          [
            33,
            4
          ]
        ],
        "starts": [
          180,
          352,
          619,
          714,
          769,
          0,
          204,
          327,
          488,
          623,
          86,
          125,
          223,
          265,
          296,
          0,
          77,
          343,
          422,
          488,
          132,
          256,
          296,
          360,
          422,
          126,
          180,
          248,
          574,
          769,
          17,
          459,
          536,
          623,
          710,
          0,
          215,
          275,
          316,
          536,
          0,
          77,
          223,
          308,
          514,
          0,
          125,
          360,
          403,
          478
        ]
      },
      {
        "orders": [
          [
            0,
            41
          ],
          [
            41,
            15
          ],
          [
            15,
            25
          ],
          [
            25,
            12
          ],
          [
            12,
            37
          ],
          [
            37,
            9
          ],
          [
            9,
            32
          ],
          [
            32,
            23
          ],
          [
            23,
            48
          ]
        ],
        "starts": [
          0,
          281,
          619,
          714,
          769,
          0,
          56,
          200,
          279,
          319,
          0,
          77,
          236,
          382,
          413,
          105,
          182,
          237,
          316,
          382,
          21,
          108,
          142,
          480,
          499,
          182,
          236,
          393,
          472,
          564,
          221,
          316,
          393,
          554,
          641,
          0,
          104,
          278,
          319,
          536,
          39,
          56,
          175,
          237,
          413,
          0,
          142,
          511,
          554,
          734
        ]
      }
    ],
    "overload": {
      "operations": [
        34,
        49
      ],
      "machine": 0,
      "interval": [
        719,
        833
      ]
    }
  }
]
```

## Replay

1. Load the named original input: each row is a job, each successive pair is a machine and duration. Flatten in job-major order. Check all starts nonnegative and finishes at most the given deadline. For each plan check every job edge and every additional order, and for every pair of operations on the same machine verify disjoint half-open intervals.
2. Construct the union of the job edges and the two lists of added edges (do not include arbitrary machine orders from either start list). Topologically sort it; compute head h(j)=max over edges i→j of h(i)+p(i), zero at sources, and tail t(i)=max over edges i→j of p(j)+t(j), zero at sinks. Confirm the path maximum max_i(h(i)+p(i)) and h(i), deadline−t(i) in the table.
3. For the indicated operations check machine and processing time against the original data, the head is at least the interval start and latest finish at most its end. A unary capacity resource cannot supply more than interval length, so sum of processing times gives the contradiction. No solver is required.

Independent exact replay confirmed both standalone schedules, acyclic union, longest paths and overloaded windows. The conclusion concerns these two specified benchmark contracts only; a feasible precedence graph alone is not a certificate that every machine can meet the deadline.
