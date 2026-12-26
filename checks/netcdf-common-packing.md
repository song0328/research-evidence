# Common affine NetCDF packing: exact 67-bit mathematical minimum and int16 impossibility

## Result
For the public ERA demonstration u/v source, exact rational common packing needs 67 code bits, and every finite IEEE64 two-round int16 decoder fails bitwise preservation.

## Primary and related sources
- https://raw.githubusercontent.com/pydata/xarray-data/master/eraint_uvz.nc
- https://cfconventions.org/Data/cf-conventions/cf-conventions-1.9/cf-conventions.html

## Scope and limits
Specific strict mathematical and two-round nearest-even decoding contracts; not storage optimum with tolerance, FMA or nonlinear decoder, scientific precision or a library defect. Same units do not erase variable identity; source significant digits2. Historical priority is not asserted; not peer reviewed.

## Proof and reproducible evidence
Source raw int16 u/v arrays shape(2,3,241,480), each694080, support sizes2756/1903, extrema ±32766. Public file bytes4168980 SHA256 8f4cd0f75418a8e8f8f957c3b007f49e68a58d1bdd0e028adeeb057889f635d2. Read raw arrays masking/scaling disabled, exact scale/offset as binary dyadic rationals in numeric metadata. Contract A: for finite rational x_i choose D with z_i=D x_i integers, gcd g of all differences z_i−z0. If any real common nonzero scale s and offset o with integer k give x_i=s k_i+o, Bezout shows g/D=s*n for nonzero integer n, so |s|≤g/D, code span≥(max z−min z)/g. Attain by g/D and offset min x, or centered codes. W bits with one reserved endpoint span at most2^W−2. Exact values u/v individually16, jointly D=2^62,g=5, span95058378054834531852⇒67 even no reserved endpoint. Choose scale5/2^62 and offset863/32, signed codes within ±47529189027417265926. This is mathematical decoding, not exact binary64 conversion of such large integers. Four extrema give only65 bits. Already-rounded output rational-lattice width60 is distinct and NOT lower bound on two-round decoder.
Contract B: finite IEEE64 s,o and exact signed int16 k, y=RN(RN(s k)+o), finite |y|<128. Product cannot overflow to infinity when o finite and y finite; product absolute nearest-even error≤2^-53|s k|+2^-1075≤c|s|+2^-1075 with c=2^-38. Addition error near final bounded output≤2^-46 conservatively, irrespective large cancellation. Take E=2^-44; total |y−(sk+o)|≤c|s|+E. For span R=1649/16, int16 code-span≤65535 ⇒ |s|≥(R−2E)/(65535+2c). Distinct outputs require distinct codes ⇒ gap≥(1−2c)|s|−2E, hence universal bound L=(1−2c)(R−2E)/(65535+2c)−2E=226636834257295/144112989052600336. Actual present codes u16825 and v−4137 decoded via exact dyadic rational nearest-even RN yield gap1073807363/562949953421312<L (~824 times smaller). Contradiction even without reserved fill, arbitrary signed scales/offset. Source individually roundtrips; passing guard not sufficient. CF1.9 §8.1 prior scale then offset known; source CF1.0 and significant_digits=2, exact bit preservation is hypothetical engineering contract, not original metadata compliance assessment.

## Independent verification
Independent native SciPy fresh raw source exact hashes and all counts, sorted gap/gcd rational audit, manual hex-to-rational and RN nearest-even all4659 source outputs; original C netCDF separate. All12 cross/source witnesses, negative six forged receipts rejected, one-source controls. Public source linked and hash fixed, no raw NetCDF redistributed.

## Exact numeric certificate
```json
{
  "source": {
    "url": "https://raw.githubusercontent.com/pydata/xarray-data/master/eraint_uvz.nc",
    "blob": "0b8ba48a77647c6170f217e25139d7fd990571fc",
    "bytes": 4168980,
    "sha256": "8f4cd0f75418a8e8f8f957c3b007f49e68a58d1bdd0e028adeeb057889f635d2",
    "variables": [
      {
        "name": "u",
        "shape": [
          2,
          3,
          241,
          480
        ],
        "units": "m s**-1",
        "attributes": {
          "scale_factor": "-0x1.9c467119c4671p-10",
          "add_offset": "0x1.af80000000000p+4",
          "_FillValue": "nan"
        },
        "raw_sha256": "ee5401c9b35a3703d105f419c9b6bfa63d67e56d5c496ca83b287bc74d41bc56",
        "count": 694080,
        "support_count": 2756,
        "min": -32766,
        "max": 32766,
        "raw_counts_sum": 694080
      },
      {
        "name": "v",
        "shape": [
          2,
          3,
          241,
          480
        ],
        "units": "m s**-1",
        "attributes": {
          "scale_factor": "-0x1.f507d41f507d4p-12",
          "add_offset": "-0x1.7800000000000p+0",
          "_FillValue": "nan"
        },
        "raw_sha256": "c28435138b197a89369421df6cd39a64da7a96516f5fb0d62ab1b04056bc142e",
        "count": 694080,
        "support_count": 1903,
        "min": -32766,
        "max": 32766,
        "raw_counts_sum": 694080
      }
    ]
  },
  "rational": {
    "D": "4611686018427387904",
    "g": "5",
    "span": "95058378054834531852",
    "minimum": 67
  },
  "two_round": {
    "span": "1649/16",
    "witness": [
      [
        "u",
        16825
      ],
      [
        "v",
        -4137
      ]
    ],
    "gap": "1073807363/562949953421312",
    "necessary": "226636834257295/144112989052600336"
  }
}
```
