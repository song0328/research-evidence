# Exact support radius for activation of hidden resistor-edge sensitivity

## Result
In an ideal grounded DC network, the fewest other independently edited candidates needed to reveal a hidden edge equals distance to a visible seed in the transfer-impedance graph.

## Primary and related sources
- https://arxiv.org/abs/1102.2950
- https://motion.me.ucsb.edu/pdf/2011d-db.pdf
- https://cpoli.github.io/engineeringkit/api/gallery/electrical_engineering/dc_circuits/plot_02_wheatstone_bridge.html

## Scope and limits
Ideal positive conductance fixed topology, boundary voltages arbitrary, independent allowed changes; not hardware/safety, AC, noise, zero-conductance removal, fixed single excitation or constrained joint edits. Known Schur updates, no priority or speed. Historical priority is not asserted; not peer reviewed.

## Proof and reproducible evidence
B boundary, I interior, each connected component meets B. Grounded A=L_II SPD by Laplacian quadratic form with boundary extended0. C=L_BI, Λ=L_BB−CA^{-1}Cᵀ. Oriented candidate boundary/interior incidence P,Q, harmonic h=−A^{-1}Cᵀv, drop z=(P−CA^{-1}Q)ᵀv=Uᵀv, R=QᵀA^{-1}Q. For diagonal increments Δ preserving positive conductances, A(h'−h)+QΔz'=0. Thus z'=(I+RΔ)^{-1}Uᵀv and Λ'−Λ=UΔ(I+RΔ)^{-1}Uᵀ; invertible since det updated A/det A>0. One-edge update δ_e/(1+δ_eR_ee)u_eu_eᵀ nonzero exactly if u_e≠0. Define candidate coupling graph edge ij iff R_ij≠0, visible seeds u_i≠0. Freeze target e and edit K. Restricted components of K uncoupled; those joined to e have zero forcing when no path from e to seed in K∪{e}, giving z'_e≡0. If |K|<shortest distance d or d=∞, this holds for every feasible signed edit. Conversely choose shortest path e=v0,…,vd, only final node seed, chordless. Make arbitrary nonzero feasible changes on v1..vd, choose excitation z_vd≠0. If new z'_e=0, row e forces z'_v1=0, then each successive row forces next zero, final row contradicts old z_vd≠0. Thus exact minimum support d, ∞ protects all, d0 already visible. Positive weighted candidate costs same induced shortest-cost path argument (no separate empirical claim).
Actual published simulation (not measurement) Wheatstone bridge edges (1,2,R1),(2,0,R2),(1,3,R3),(3,0,Rx),(2,3,Rg), resistances1000,1000,472,472,50Ω, boundary1,0. Λ scalar conductance23/14750 S matrix [[+,−],[−,+]], U drops first four ±1/2, central meter0, distance[0,0,0,0,1]. Meter alone50→100 leaves response. Source sweep R3=471.5, delta1/445096 S, meter drop at1V −25/1482946 and conductance2313223/1482946000; with meter100 drop−25/788648, conductance1230199/788648000, marginal −25/4678089588032. R_meter,R3=5900/393 nonzero. Synthetic distance2: midpoints2,3,4 each connected by unit edges to1,0 and unit triangle; candidates2–3,2–4,1–4. U=[[0,0,1/2],[0,0,−1/2]], R=[[2/5,1/5,0],[1/5,2/5,1/5],[0,1/5,3/10]], distances2,1,0. Both edits+1 give target drop coefficient(1/89,−1/89); each alone invisible. Orientation zero relations invariant. Independent direct KCL/Cramer's rule and known Woodbury formulas tie; distance criterion is scoped result.

## Independent verification
Independent actual root: 405+27+1458=1890 configurations exact Cramer's rule and KCL,493 protected subcritical/infinite,23 exact shortest-support controls, every target update checked versus response. Disconnected fixture each component grounded with parallel and boundary-only candidate; floating component rejected. Author native exact bridge and distance2,100 weighted graph controls 3200 comparisons. Actual engineeringkit primary topology/values independently reopened.

## Exact numeric certificate
```json
{
  "literal_fixtures": [
    {
      "vertices": 4,
      "boundary": [
        1,
        0
      ],
      "edges": [
        [
          1,
          2,
          "1/1000"
        ],
        [
          2,
          0,
          "1/1000"
        ],
        [
          1,
          3,
          "1/472"
        ],
        [
          3,
          0,
          "1/472"
        ],
        [
          2,
          3,
          "1/50"
        ]
      ],
      "candidate_edges": [
        0,
        1,
        2,
        3,
        4
      ]
    },
    {
      "vertices": 5,
      "boundary": [
        1,
        0
      ],
      "edges": [
        [
          1,
          2,
          1
        ],
        [
          1,
          3,
          1
        ],
        [
          1,
          4,
          1
        ],
        [
          2,
          0,
          1
        ],
        [
          3,
          0,
          1
        ],
        [
          4,
          0,
          1
        ],
        [
          2,
          3,
          1
        ],
        [
          2,
          4,
          1
        ],
        [
          3,
          4,
          1
        ]
      ],
      "candidate_edges": [
        6,
        7,
        2
      ]
    },
    {
      "vertices": 5,
      "boundary": [
        0,
        2,
        3
      ],
      "edges": [
        [
          0,
          1,
          2
        ],
        [
          1,
          2,
          3
        ],
        [
          2,
          1,
          1
        ],
        [
          3,
          4,
          4
        ],
        [
          3,
          4,
          1
        ],
        [
          0,
          2,
          1
        ]
      ],
      "candidate_edges": [
        0,
        1,
        2,
        3,
        4,
        5
      ]
    },
    {
      "vertices": 4,
      "boundary": [
        0,
        1
      ],
      "edges": [
        [
          0,
          1,
          1
        ],
        [
          2,
          3,
          1
        ]
      ],
      "candidate_edges": [
        0,
        1
      ]
    },
    {
      "vertices": 3,
      "boundary": [
        0,
        1
      ],
      "edges": [
        [
          0,
          2,
          0
        ]
      ],
      "candidate_edges": [
        0
      ]
    },
    {
      "vertices": 3,
      "boundary": [
        0,
        1
      ],
      "edges": [
        [
          0,
          2,
          1
        ],
        [
          1,
          2,
          1
        ]
      ],
      "candidate_edges": [
        0,
        0
      ]
    }
  ]
}
```
