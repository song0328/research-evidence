# Exact coefficient stability and all-frequency gain certificates for two IIR examples

## Result
Independent robust SOS coefficient boxes require 8/9 and 7 uniform fractional bits for the chosen radii; denominator-only deterministic gain contract requires 17 and 15 bits.

## Primary and related sources
- https://docs.scipy.org/doc/scipy/reference/generated/scipy.signal.sosfilt.html
- https://docs.scipy.org/doc/scipy/reference/generated/scipy.signal.butter.html
- https://www2.math.uconn.edu/~olshevsky/papers/schurcohn_s.pdf

## Scope and limits
Only exact binary64 source coefficients interpreted as rationals, stated closed independent perturbation boxes and deterministic denominator quantization. Not finite-word execution, controlled-system stability, limit cycles, hardware memory bytes, scientific or safety assurance, or algorithmic novelty. Historical priority is not asserted; not peer reviewed.

## Proof and reproducible evidence
Actual SciPy1.17.0 NumPy2.3.5 design calls elliptic 13th order (13,.009,80,.05), Butterworth10 highpass(10,15,"hp",fs=1000), exact binary64 coefficient hexadecimal arrays attached. Real p leading A, constant B strict disk stability implies |B|<|A| by product roots. Reverse p* has same modulus on unit circle. Boundary zero of p coincides with p* and hence reduced (Ap−Bp*)/z; when no boundary zeros, Rouché Eq gives equal zero-count for p and Ap−Bp*, division by z subtracts one. Hence strict stability iff leading-tail inequality and strict recursive reduced polynomial, base constant. Positive common scale irrelevant. Radius R replace p(z) with p(Rz). Exact direct Ellip13 first fail degree6, all7 SOS stable, strict radius direct fails1.001/1.01, passes1.02; numerator-denominator gcd0 (no exact cancellation). This is coefficient model, not arithmetic inside filter execution.
For monic second-order denominator z²+a z+b strict radius R: Δ=a²−4b<0 gives conjugate modulus²=b<R²; else max absolute root=(|a|+sqrtΔ)/2 ⇒2R−|a|>0 and Δ<(2R−|a|)². Equivalently b<R², R²±aR+b>0 (endpoint signs plus product bound), strict. First-order |a|<R (structural zero coefficient fixed). Grant independently each nonstructural coefficient error ±2^{−p−1}; margins affine, minima at four corners, so exact robust iff every margin>0. Enumerate nonnegative fractional bit budgets per coefficient, per-section minimal sum and uniform max; no coupling across sections. Roots independently checked at95,964 exact corners. Ellip13 R1 uniform8 min sum78 vs all104, R999/1000 uniform9 min sum79 vs117; Butter10 at both uniform7 sum70. Deterministic p8 Ellip13 at smaller radius passes even when robust corner fails: different contracts.
Gain: hold original numerators, round each denominator coefficient to nearest-even dyadic step2^{-p}. For x=cosω, denominator magnitude² for section z²+az+b is D(x)=1+a²+b²−2b+2a(1+b)x+4bx²; first-order structural b0 fits. Multiply across sections. Both nominal and rounded stable give positive denominators. Relative POWER ratio D0/Dp in [99/100,101/100] equivalent to nonnegative polynomials 100D0−99Dp,101Dp−100D0 on [−1,1], extend through unchanged numerator zeros. Dyadic subinterval Bernstein coefficient certificate covers full interval (prefix-free leaves Kraft sum1, every coefficient nonnegative), or independent Mobius z=(1+it)/(1−it), y=t²≥0 gives quadratic magnitude after clearing positive denominator (1+a+b)²+[2(1+a+b)(−1+a−b)+4(1−b)²]y+(−1+a−b)²y². Products yield comparison polynomials on nonnegative axis, Sturm no positive roots and positive endpoints/leading coefficient prove positivity; earlier rational negative points or unstability reject each smaller integer width. Exact minima17 Ellip13 and15 Butter10; earlier widths0..7/0..6 fail stability, then attached rational x witnesses violate gain. Native finite grid only corroborates (65537 grid points); exact final min/max approximate .994319/1.007204 and .994621/1.007569. Source doc Butter waveform linspace versus arange differs at135 tone positions, code coefficients same; no byte-identical waveform claim, theorem unchanged.

## Independent verification
Root independent12 author scripts exact replay, 95964 separate root/discriminant tests, independent rational Mobius/Sturm no positive roots for both final width gain polys, all smaller rejected. Five stability and four gain tamper cases, source installed coefficient arrays exact. Standard Schur–Cohn/Jury/Sturm/Bernstein prior.

## Exact numeric certificate
```json
{
  "scipy": "1.17.0",
  "numpy": "2.3.5",
  "filters": [
    {
      "name": "ellip13",
      "args": [
        13,
        0.009,
        80,
        0.05
      ],
      "kwargs": {},
      "b": [
        "0x1.0b7deed088aa5p-14",
        "-0x1.61f43aaa5718fp-11",
        "0x1.a4ba17a652029p-9",
        "-0x1.2462c8fc11798p-7",
        "0x1.0018c4829b9a4p-6",
        "-0x1.1111690f94fbfp-6",
        "0x1.e25ba7f420d7dp-8",
        "0x1.e25ba7f420d8ep-8",
        "-0x1.1111690f94fbdp-6",
        "0x1.0018c4829b9a2p-6",
        "-0x1.2462c8fc1179ap-7",
        "0x1.a4ba17a652027p-9",
        "-0x1.61f43aaa5718bp-11",
        "0x1.0b7deed088aa3p-14"
      ],
      "a": [
        "0x1.0000000000000p+0",
        "-0x1.90b6867a4aa61p+3",
        "0x1.21e63fb616c3dp+6",
        "-0x1.00b1f1b813e61p+8",
        "0x1.365ff9b930d67p+9",
        "-0x1.0e926e55eefebp+10",
        "0x1.5deabc40ea1c8p+10",
        "-0x1.53dace7ba6dcbp+10",
        "0x1.efc9013cec10fp+9",
        "-0x1.0c3ac712a82ddp+9",
        "0x1.a27d86b749474p+7",
        "-0x1.bdc2f0a2a46dbp+5",
        "0x1.228a5d4463423p+3",
        "-0x1.5e0f6e9a3506ep-1"
      ],
      "sos": [
        [
          "0x1.0b7deed088aa5p-14",
          "0x1.0b7deed088aa5p-14",
          "0x0.0p+0",
          "0x1.0000000000000p+0",
          "-0x1.daa70010276e9p-1",
          "0x0.0p+0"
        ],
        [
          "0x1.0000000000000p+0",
          "-0x1.c9da1f13b95f7p+0",
          "0x1.ffffffffffffcp-1",
          "0x1.0000000000000p+0",
          "-0x1.debe3ba3a7108p+0",
          "0x1.c1a839c925b8bp-1"
        ],
        [
          "0x1.0000000000000p+0",
          "-0x1.ee620afdc16d9p+0",
          "0x1.0000000000000p+0",
          "0x1.0000000000000p+0",
          "-0x1.e746e68898274p+0",
          "0x1.d5bcb95b313bdp-1"
        ],
        [
          "0x1.0000000000000p+0",
          "-0x1.f53f5b83f6d07p+0",
          "0x1.fffffffffffffp-1",
          "0x1.0000000000000p+0",
          "-0x1.eee54a78bfbc8p+0",
          "0x1.e7a54a86102efp-1"
        ],
        [
          "0x1.0000000000000p+0",
          "-0x1.f77ad61b42d84p+0",
          "0x1.0000000000000p+0",
          "0x1.0000000000000p+0",
          "-0x1.f3e4dd38c0299p+0",
          "0x1.f359e2a5afbeap-1"
        ],
        [
          "0x1.0000000000000p+0",
          "-0x1.f859b11d40ef4p+0",
          "0x1.0000000000001p+0",
          "0x1.0000000000000p+0",
          "-0x1.f6d827eeee43ap+0",
          "0x1.fa2acab3282ddp-1"
        ],
        [
          "0x1.0000000000000p+0",
          "-0x1.f8aae48f1a44ap+0",
          "0x1.ffffffffffffep-1",
          "0x1.0000000000000p+0",
          "-0x1.f8b941fd94173p+0",
          "0x1.fe52ff91f6cbep-1"
        ]
      ]
    },
    {
      "name": "butter10",
      "args": [
        10,
        15,
        "hp"
      ],
      "kwargs": {
        "fs": 1000
      },
      "b": [
        "0x1.7ac647a9b95d1p-1",
        "-0x1.d977d99427b45p+2",
        "0x1.0a536a6356557p+5",
        "-0x1.6319e32f1dc74p+6",
        "0x1.36b6a6c93a0e5p+7",
        "-0x1.74db2e8b1277ap+7",
        "0x1.36b6a6c93a0e5p+7",
        "-0x1.6319e32f1dc74p+6",
        "0x1.0a536a6356557p+5",
        "-0x1.d977d99427b45p+2",
        "0x1.7ac647a9b95d1p-1"
      ],
      "a": [
        "0x1.0000000000000p+0",
        "-0x1.2cb8a6d580ec3p+3",
        "0x1.3e113f66e5222p+5",
        "-0x1.8ee1eec6ebceep+6",
        "0x1.4869fdd7b75c8p+7",
        "-0x1.72fab928293e2p+7",
        "0x1.2321e282d3bb8p+7",
        "-0x1.3974b84cd91a1p+6",
        "0x1.bb214064a3a30p+4",
        "-0x1.735f0681d97f4p+2",
        "0x1.1837129a13011p-1"
      ],
      "sos": [
        [
          "0x1.7ac647a9b95d1p-1",
          "-0x1.7ac647a9b95d1p+0",
          "0x1.7ac647a9b95d1p-1",
          "0x1.0000000000000p+0",
          "-0x1.d260c6e69ac3ep+0",
          "0x1.a8ea044b7dad8p-1"
        ],
        [
          "0x1.0000000000000p+0",
          "-0x1.0000000000000p+1",
          "0x1.0000000000000p+0",
          "0x1.0000000000000p+0",
          "-0x1.d64b09f13f300p+0",
          "0x1.b0c779f1ae461p-1"
        ],
        [
          "0x1.0000000000000p+0",
          "-0x1.0000000000000p+1",
          "0x1.0000000000000p+0",
          "0x1.0000000000000p+0",
          "-0x1.ddeca70684467p+0",
          "0x1.c01c1f0b774a1p-1"
        ],
        [
          "0x1.0000000000000p+0",
          "-0x1.0000000000000p+1",
          "0x1.0000000000000p+0",
          "0x1.0000000000000p+0",
          "-0x1.e8d7a05fe2243p+0",
          "0x1.d60afd006118bp-1"
        ],
        [
          "0x1.0000000000000p+0",
          "-0x1.0000000000000p+1",
          "0x1.0000000000000p+0",
          "0x1.0000000000000p+0",
          "-0x1.f6551e6dc702ap+0",
          "0x1.f124c35f8a693p-1"
        ]
      ]
    }
  ],
  "robust": {
    "result": [
      {
        "filter": "ellip13",
        "radius": "1",
        "uniform": 8,
        "cost": 78,
        "options": [
          [
            [
              3
            ]
          ],
          [
            [
              7,
              7
            ]
          ],
          [
            [
              6,
              7
            ],
            [
              7,
              6
            ]
          ],
          [
            [
              6,
              6
            ]
          ],
          [
            [
              5,
              7
            ],
            [
              6,
              6
            ],
            [
              7,
              5
            ]
          ],
          [
            [
              5,
              6
            ]
          ],
          [
            [
              5,
              8
            ]
          ]
        ]
      },
      {
        "filter": "ellip13",
        "radius": "999/1000",
        "uniform": 9,
        "cost": 79,
        "options": [
          [
            [
              3
            ]
          ],
          [
            [
              7,
              7
            ]
          ],
          [
            [
              6,
              7
            ],
            [
              7,
              6
            ]
          ],
          [
            [
              6,
              6
            ]
          ],
          [
            [
              5,
              7
            ],
            [
              6,
              6
            ],
            [
              7,
              5
            ]
          ],
          [
            [
              5,
              6
            ]
          ],
          [
            [
              5,
              9
            ]
          ]
        ]
      },
      {
        "filter": "butter10",
        "radius": "1",
        "uniform": 7,
        "cost": 70,
        "options": [
          [
            [
              7,
              7
            ]
          ],
          [
            [
              7,
              7
            ]
          ],
          [
            [
              7,
              7
            ]
          ],
          [
            [
              7,
              7
            ]
          ],
          [
            [
              7,
              7
            ]
          ]
        ]
      },
      {
        "filter": "butter10",
        "radius": "999/1000",
        "uniform": 7,
        "cost": 70,
        "options": [
          [
            [
              7,
              7
            ]
          ],
          [
            [
              7,
              7
            ]
          ],
          [
            [
              7,
              7
            ]
          ],
          [
            [
              7,
              7
            ]
          ],
          [
            [
              7,
              7
            ]
          ]
        ]
      }
    ],
    "corner_checks": 95964
  },
  "gain": [
    {
      "filter": "ellip13",
      "states": [
        [
          0,
          "unstable"
        ],
        [
          1,
          "unstable"
        ],
        [
          2,
          "unstable"
        ],
        [
          3,
          "unstable"
        ],
        [
          4,
          "unstable"
        ],
        [
          5,
          "unstable"
        ],
        [
          6,
          "unstable"
        ],
        [
          7,
          "unstable"
        ],
        [
          8,
          "negative",
          "1"
        ],
        [
          9,
          "negative",
          "1"
        ],
        [
          10,
          "negative",
          "7/8"
        ],
        [
          11,
          "negative",
          "1"
        ],
        [
          12,
          "negative",
          "63/64"
        ],
        [
          13,
          "negative",
          "253/256"
        ],
        [
          14,
          "negative",
          "1011/1024"
        ],
        [
          15,
          "negative",
          "4045/4096"
        ],
        [
          16,
          "negative",
          "1011/1024"
        ],
        [
          17,
          "positive",
          [
            0,
            0
          ]
        ]
      ]
    },
    {
      "filter": "butter10",
      "states": [
        [
          0,
          "unstable"
        ],
        [
          1,
          "unstable"
        ],
        [
          2,
          "unstable"
        ],
        [
          3,
          "unstable"
        ],
        [
          4,
          "unstable"
        ],
        [
          5,
          "unstable"
        ],
        [
          6,
          "unstable"
        ],
        [
          7,
          "negative",
          "1"
        ],
        [
          8,
          "negative",
          "1"
        ],
        [
          9,
          "negative",
          "3/4"
        ],
        [
          10,
          "negative",
          "1"
        ],
        [
          11,
          "negative",
          "1"
        ],
        [
          12,
          "negative",
          "255/256"
        ],
        [
          13,
          "negative",
          "127/128"
        ],
        [
          14,
          "negative",
          "511/512"
        ],
        [
          15,
          "positive",
          [
            0,
            0
          ]
        ]
      ]
    }
  ]
}
```
