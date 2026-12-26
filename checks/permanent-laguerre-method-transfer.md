# Exact method transfer: permanent twin classes and second Laguerre residue certificates

## Result
Two independent scoped applications: proportional-minor grouping for two flexible rows; exact all-n second Laguerre cutoffs 9,430 and 921 in two fixed families.

## Primary and related sources
- https://arxiv.org/pdf/math/0202034
- https://link.springer.com/article/10.1007/s40993-024-00532-7
- https://research.luminaryoddities.org/LO-2026-0688/v/2

## Scope and limits
Methods rely on established nonnegative permanent half-plane theorem, graph module optimization and residue polynomials. Fixed two rows/weights and named partition families only; no causal, universal speed, corrected prior parity novelty or full Laguerre conjecture. Historical priority is not asserted; not peer reviewed.

## Proof and reproducible evidence
Permanent: B nonnegative (n−2)×n; W_ij=per(B after omitting i,j), q=Σ_{i<j} W_ij x_ix_j. Choe–Oxley–Sokal–Wagner Thm10.2 permanent half-plane property and Prop4.2 multi-affine duality give q stable or identically0 (rotate domain). For nonloop i,j with W_ij=0, ∂i,∂j linear real forms in other vars. Real-specialize other vars; stability by limit (or zero). If forms opposite signs at some real vector, choose positive imaginary parts in cancelling ratio and real parts cancelling constant to get a root in upper halfplane, contradiction. Thus two nonzero linear forms positively proportional (otherwise independent or opposite proportional gives opposite signs). Nonloop zeros form equivalence classes; cross positive, W_ij=a_i a_j w_IJ. Zero rows loops, and induced exclusive isolated no cut influence. Two binary flexible rows with fixed per-column total0/1/2: Laplace expansion over both rows constant shared/shared 2W and shared/exclusive W; exclusive/exclusive contributes W iff on opposite sides. Weighted MaxCut across proportional modules. If no individual row quota, optimize each active class all one side (objective affine in total selected class weight holding others fixed). If fixed quota K and a_i uniform within each active class, two split classes admit opposite one-element swaps preserving quota; average objective strictly greater than starting by2w_IJ a_I a_J. Thus at most one active class split in every optimum. Isolated vertices independent. Heterogeneous fixed-quota counterexample actual masks optimum21937542149376 vs at-most-one-split20300455768320, coherent19000371398400. Actual grid fixture is constructed combinatorial input, not external benchmark. No permanent-computation speed theorem.
Laguerre: part multiset A size m (repeated entries distinguished), period P=lcm(A). D(z)=∏(1−z^a), 1/D=N(z)/(1−z^P)^m, N=∏(1+z^a+…+z^(P−a)). n=r+tP ⇒p_A(n)=Σ_{j=0}^{m−1}N_{r+jP} C(t−j+m−1,m−1), polynomial valid ALL t≥0 because absent coefficients vanish for upper integer0..m−2. For order2 half Laguerre h(n)=3p(n+2)^2−4p(n+1)p(n+3)+p(n)p(n+4); on each residue all shifted terms fixed residue and carry, degree≤2(m−1). Exact Newton forward differences at t0: F(t0+s)=Σ Δ^jF(t0) C(s,j); nonnegative coefficients and positive constant certify strict all s≥0; similarly negative, all zero identically. Evaluate enough values (degree bound+1), finite scan below tail ensures sharp last negative. Numerator recurrence N_new[i]=N_old[i]+N_new[i−a]−N_old[i−P] independently checked. A={1..9}, P2520, actual all degree12, positive forward differences at t0=4 for all residues; last negative9429 h=−101391555439101085929259165, h9430=1601682025500398435985840910528, no zeros before10080. Thus strict cutoff9430 left index. A={1,1,1,1,300}, P300, degree4, all positive from t0=4 and last negative920, h919=−20352,h920=−5200,h921=9984, cutoff921. A={1..8}, P840 parity all even positive odd negative, already-known corrected parity, not new. A={1,1,2,2,3,3} signs +,0,+,−,+,− mod6 and A={1,1,1,1,2,2} +,0 mod2 known controls. Recent Schubr v2 broader eventual criterion and corrections already credited; full PDF unavailable independently, do not assert priority. Third order p13 separate record.

## Independent verification
Independent Ryser every minor and every winning permanent; 256 binary2×4 matrices×81 totals,65536 cuts,47880 fixed K checks where uniform, explicit loop/shared/absent and unequal-weight control. Four actual fixture optima5,55,98,21937542149376, strong direct ties. Independent numerator coefficient method + original coin DP + denominator recurrence all3668 residue flag arrays equal; author dump2658625 chars FNV beeb7531ceb0b1a0. No firstness.

## Exact numeric certificate
```json
{
  "permanent_fixture_outputs": [
    {
      "name": "COSW_example10_2",
      "W": [
        [
          "0",
          "1",
          "1",
          "2"
        ],
        [
          "1",
          "0",
          "1",
          "1"
        ],
        [
          "1",
          "1",
          "0",
          "1"
        ],
        [
          "2",
          "1",
          "1",
          "0"
        ]
      ],
      "G": [
        [
          0
        ],
        [
          1
        ],
        [
          2
        ],
        [
          3
        ]
      ],
      "out": [
        {
          "best": "5",
          "limited": "5",
          "canonical": "5",
          "masks": [
            3,
            5,
            10,
            12
          ]
        },
        {
          "K": 2,
          "best": "5",
          "limited": "5",
          "canonical": "5",
          "masks": [
            3,
            5,
            10,
            12
          ]
        }
      ]
    },
    {
      "name": "COSW_module_lift",
      "W": [
        [
          "0",
          "0",
          "0",
          "1",
          "1",
          "1",
          "1",
          "1",
          "1",
          "1",
          "1",
          "1",
          "2",
          "2"
        ],
        [
          "0",
          "0",
          "0",
          "1",
          "1",
          "1",
          "1",
          "1",
          "1",
          "1",
          "1",
          "1",
          "2",
          "2"
        ],
        [
          "0",
          "0",
          "0",
          "1",
          "1",
          "1",
          "1",
          "1",
          "1",
          "1",
          "1",
          "1",
          "2",
          "2"
        ],
        [
          "1",
          "1",
          "1",
          "0",
          "0",
          "0",
          "0",
          "1",
          "1",
          "1",
          "1",
          "1",
          "1",
          "1"
        ],
        [
          "1",
          "1",
          "1",
          "0",
          "0",
          "0",
          "0",
          "1",
          "1",
          "1",
          "1",
          "1",
          "1",
          "1"
        ],
        [
          "1",
          "1",
          "1",
          "0",
          "0",
          "0",
          "0",
          "1",
          "1",
          "1",
          "1",
          "1",
          "1",
          "1"
        ],
        [
          "1",
          "1",
          "1",
          "0",
          "0",
          "0",
          "0",
          "1",
          "1",
          "1",
          "1",
          "1",
          "1",
          "1"
        ],
        [
          "1",
          "1",
          "1",
          "1",
          "1",
          "1",
          "1",
          "0",
          "0",
          "0",
          "0",
          "0",
          "1",
          "1"
        ],
        [
          "1",
          "1",
          "1",
          "1",
          "1",
          "1",
          "1",
          "0",
          "0",
          "0",
          "0",
          "0",
          "1",
          "1"
        ],
        [
          "1",
          "1",
          "1",
          "1",
          "1",
          "1",
          "1",
          "0",
          "0",
          "0",
          "0",
          "0",
          "1",
          "1"
        ],
        [
          "1",
          "1",
          "1",
          "1",
          "1",
          "1",
          "1",
          "0",
          "0",
          "0",
          "0",
          "0",
          "1",
          "1"
        ],
        [
          "1",
          "1",
          "1",
          "1",
          "1",
          "1",
          "1",
          "0",
          "0",
          "0",
          "0",
          "0",
          "1",
          "1"
        ],
        [
          "2",
          "2",
          "2",
          "1",
          "1",
          "1",
          "1",
          "1",
          "1",
          "1",
          "1",
          "1",
          "0",
          "0"
        ],
        [
          "2",
          "2",
          "2",
          "1",
          "1",
          "1",
          "1",
          "1",
          "1",
          "1",
          "1",
          "1",
          "0",
          "0"
        ]
      ],
      "G": [
        [
          0,
          1,
          2
        ],
        [
          3,
          4,
          5,
          6
        ],
        [
          7,
          8,
          9,
          10,
          11
        ],
        [
          12,
          13
        ]
      ],
      "out": [
        {
          "best": "55",
          "limited": "55",
          "canonical": "55",
          "masks": [
            127,
            16256
          ]
        },
        {
          "K": 7,
          "best": "55",
          "limited": "55",
          "canonical": "55",
          "masks": [
            127,
            16256
          ]
        }
      ]
    },
    {
      "name": "NetworkX_grid4x4_opposite_corner_rows",
      "W": [
        [
          "0",
          "4",
          "6",
          "4",
          "4",
          "8",
          "8",
          "10"
        ],
        [
          "4",
          "0",
          "8",
          "4",
          "4",
          "4",
          "8",
          "8"
        ],
        [
          "6",
          "8",
          "0",
          "4",
          "4",
          "10",
          "4",
          "8"
        ],
        [
          "4",
          "4",
          "4",
          "0",
          "2",
          "4",
          "4",
          "4"
        ],
        [
          "4",
          "4",
          "4",
          "2",
          "0",
          "4",
          "4",
          "4"
        ],
        [
          "8",
          "4",
          "10",
          "4",
          "4",
          "0",
          "8",
          "6"
        ],
        [
          "8",
          "8",
          "4",
          "4",
          "4",
          "8",
          "0",
          "4"
        ],
        [
          "10",
          "8",
          "8",
          "4",
          "4",
          "6",
          "4",
          "0"
        ]
      ],
      "G": [
        [
          0
        ],
        [
          1
        ],
        [
          2
        ],
        [
          3
        ],
        [
          4
        ],
        [
          5
        ],
        [
          6
        ],
        [
          7
        ]
      ],
      "out": [
        {
          "best": "98",
          "limited": "98",
          "canonical": "98",
          "masks": [
            43,
            51,
            204,
            212
          ]
        },
        {
          "K": 4,
          "best": "98",
          "limited": "98",
          "canonical": "98",
          "masks": [
            43,
            51,
            204,
            212
          ]
        }
      ]
    },
    {
      "name": "unequal_fixed_row_count_negative",
      "W": [
        [
          "0",
          "0",
          "0",
          "243757817856",
          "92860121088",
          "220542787584",
          "24665969664",
          "357656560128",
          "69645090816",
          "150897696768"
        ],
        [
          "0",
          "0",
          "0",
          "2071941451776",
          "789311029248",
          "1874613694464",
          "209660742144",
          "3040080761088",
          "591983271936",
          "1282630422528"
        ],
        [
          "0",
          "0",
          "0",
          "2193820360704",
          "835741089792",
          "1984885088256",
          "221993726976",
          "3218909041152",
          "626805817344",
          "1358079270912"
        ],
        [
          "243757817856",
          "2071941451776",
          "2193820360704",
          "0",
          "0",
          "0",
          "240173144064",
          "3482510588928",
          "688257368064",
          "1491224297472"
        ],
        [
          "92860121088",
          "789311029248",
          "835741089792",
          "0",
          "0",
          "0",
          "91494531072",
          "1326670700544",
          "262193283072",
          "568085446656"
        ],
        [
          "220542787584",
          "1874613694464",
          "1984885088256",
          "0",
          "0",
          "0",
          "217299511296",
          "3150842913792",
          "622709047296",
          "1349202935808"
        ],
        [
          "24665969664",
          "209660742144",
          "221993726976",
          "240173144064",
          "91494531072",
          "217299511296",
          "0",
          "0",
          "69645090816",
          "150897696768"
        ],
        [
          "357656560128",
          "3040080761088",
          "3218909041152",
          "3482510588928",
          "1326670700544",
          "3150842913792",
          "0",
          "0",
          "1009853816832",
          "2188016603136"
        ],
        [
          "69645090816",
          "591983271936",
          "626805817344",
          "688257368064",
          "262193283072",
          "622709047296",
          "69645090816",
          "1009853816832",
          "0",
          "0"
        ],
        [
          "150897696768",
          "1282630422528",
          "1358079270912",
          "1491224297472",
          "568085446656",
          "1349202935808",
          "150897696768",
          "2188016603136",
          "0",
          "0"
        ]
      ],
      "G": [
        [
          0,
          1,
          2
        ],
        [
          3,
          4,
          5
        ],
        [
          6,
          7
        ],
        [
          8,
          9
        ]
      ],
      "out": [
        {
          "K": 2,
          "best": "21937542149376",
          "limited": "20300455768320",
          "canonical": "19000371398400",
          "masks": [
            640
          ]
        }
      ]
    }
  ],
  "laguerre_families": [
    {
      "A": [
        1,
        2,
        3,
        4,
        5,
        6,
        7,
        8,
        9
      ],
      "P": 2520,
      "D": 16,
      "t0": 4,
      "hist": {
        "12": 2520
      },
      "tails": {
        "positive": 2520,
        "negative": 0,
        "zero": 0,
        "mixed": 0
      },
      "lastNegative": null
    },
    {
      "A": [
        1,
        2,
        3,
        4,
        5,
        6,
        7,
        8
      ],
      "P": 840,
      "D": 14,
      "t0": 0,
      "hist": {
        "10": 840
      },
      "tails": {
        "positive": 420,
        "negative": 420,
        "zero": 0,
        "mixed": 0
      },
      "lastNegative": null
    },
    {
      "A": [
        1,
        1,
        1,
        1,
        300
      ],
      "P": 300,
      "D": 8,
      "t0": 4,
      "hist": {
        "4": 300
      },
      "tails": {
        "positive": 300,
        "negative": 0,
        "zero": 0,
        "mixed": 0
      },
      "lastNegative": null
    },
    {
      "A": [
        1,
        1,
        2,
        2,
        3,
        3
      ],
      "P": 6,
      "D": 10,
      "t0": 0,
      "hist": {
        "0": 1,
        "6": 5
      },
      "tails": {
        "positive": 3,
        "negative": 2,
        "zero": 1,
        "mixed": 0
      },
      "lastNegative": null
    },
    {
      "A": [
        1,
        1,
        1,
        1,
        2,
        2
      ],
      "P": 2,
      "D": 10,
      "t0": 0,
      "hist": {
        "0": 1,
        "6": 1
      },
      "tails": {
        "positive": 1,
        "negative": 0,
        "zero": 1,
        "mixed": 0
      },
      "lastNegative": null
    }
  ]
}
```
