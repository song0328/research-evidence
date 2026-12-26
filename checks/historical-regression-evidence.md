# Exact outage-aware retention of historical regression witnesses

## Result
On 311 archived Defects4J multifault revisions, preserve every available union distinction after one class outage and one further method omission with 446 of 731 named witnesses.

## Primary and related sources
- https://arxiv.org/abs/2108.04455
- https://github.com/coinse/Defects4J-multifault/tree/1c7e7b1615eb5ed4b2b20a43173bdc3c8caa05a1/multiple_faults
- https://ir.cwi.nl/pub/18037/
- https://doi.org/10.1145/152388.152391

## Scope and limits
Relative archival evidence preservation, not a live regression suite, actual failure diagnosis or absolute resilience. Outage is hypothetical, test names are not cross-version executable code. Standard test-cover methods known; no speed or priority. Historical priority is not asserted; not peer reviewed.

## Proof and reproducible evidence
Let a revision have labels L, methods T, original supports S_b. P(t)={b:t∈S_b}. For A⊆L define U(A)=∪_{b∈A}S_b (archive lookup, not physical OR). Fix an unavailable class G, optionally none, plus at most q further individual omissions. To preserve every directed distinction U(A)⊄U(B) relative to remaining archive, it is necessary/sufficient to preserve D_{b,B}=S_b\∪_{a∈B}S_a for every b∉B, since any union difference has a source b, and take A=B∪{b} for necessity. On D=D_{b,B}\G requirement is |X∩D|≥min(q+1,|D|): if selected witnesses fewer, omit all, leaving original witness; otherwise positive distinction survives exactly when original does. For fixed q, enumerate each b and W equal union of ≤q+1 observed patterns P(t) for t∈S_b; add D_b(W)={t∈S_b:P(t)⊆W} and full S_b. Each is an actual difference (B=L\W). Impose all class-outage thresholds. For any missed D choose r=min(q+1,|D|) surviving witnesses; their pattern union W avoids B, D_b(W)\G⊂D contains those r, hence generated threshold implies target. Complexity O(p^{q+1}) pattern candidates per label; not general polynomial minimum test-cover. Omitting classes absent from a support duplicates no-loss row. Strong direct overlapping-label enumeration ties.
Across revisions, join methods appearing in same full S_b; all obligation subsets lie inside such components, cost decomposes exactly. In a single-support component with class sizes n_g and N=Σn_g, for q=1 candidate k is feasible iff k≥min(2,N) and c_g=min(n_g,k−min(2,N−n_g))≥0 for each g and Σc_g≥k. Fill up to caps to attain, minimize k; #all minimum portfolios is coefficient [x^k]∏_gΣ_{j=0}^{c_g} C(n_g,j)x^j. Mandatory in any feasible portfolio iff appears in some row of size=demand (if not, choose all others); all-minimum classification can also test each method with availability−1 leaving original demand fixed. Coupled components exact subset enumeration (actual largest8; declared general cap20). For transition keep old selected names still present, group occupancies o_g, o=sum o_g. At k new additions H=o+k, cap_add=min(n_g−o_g,H−min(2,N−n_g)−o_g), same feasibility and minimum proof. If some destination obligation support intersects previous entire archive in fewer than its demand, no old portfolio suffices. Version order increasing IDs only.
Actual pinned An–Yoon–Yoo archive includes Chart/Lang/Time/Math/Closure all revisions; parse JSON version→label→method list and exact CSV label→version pairs excluding self. Define class by removing last dot-token of method, project-scope names. Actual supports within each revision disjoint except 18 equal Time8/9 cases, never proper overlap, thus no additional all-union constraints beyond each nonempty support on this archive; theorem general overlap validated independently. Exact results by project: distinct→min Chart86→35, Lang118→76, Time71→37, Math166→131, Closure290→167. Total311 revisions,2909 label appearances,731→446, mandatory346, version-method occurrences5162→4009. Absolute limit: only48/2909 label appearances survive both outages in the full archive for every loss choice; selector creates no evidence. 296/306 destination steps require witnesses outside entire prior archive, 435 minimal additions for independent transitions, max4; not global switching optimization. Policies no outage303, method-only412, class-only352, both446. Pair-only failure example one class with duplicates x1,x2,y1,y2,z1,z2; labels a=x,z; b=y,z; c=x,y; selecting all x,y preserves individual/pair distinctions after one loss but collapses a∪b versus c. Original fault-revealer logs not rerun; archive provenance and model only.

## Independent verification
Earlier independent native source proof 329 hashes including319 trigger files and ten CSV/JSON; 44852 explicit outage scenarios, 1095098 pattern witnesses,1462 all-minimum include/exclude probes and306 direct MILP transition comparisons. New V8 replay directly fetched all ten public pinned files, verified exact ordered CSV pairs, rebuilt support DSU, binomial capacity DP and exhaustive actual coupled components≤8. Every per-project optimum, mandatory count and #optima exactly matched. Source archive read-only, no raw redistribution.

## Exact numeric certificate
```json
{
  "public_commit": "1c7e7b1615eb5ed4b2b20a43173bdc3c8caa05a1",
  "source_blobs": [
    {
      "project": "Chart",
      "json": "191a38d91b51a7c5a2c4196e62f0a8232bbfd11d",
      "csv": "cb1c48462a97de9c1f2715490fc4348bd78d36b3"
    },
    {
      "project": "Lang",
      "json": "59c311efe804ec672c91c9239550605e8c975408",
      "csv": "250f16d4c0b5115df24f63b5e11801d245c2a88e"
    },
    {
      "project": "Time",
      "json": "26aa89abdc5352d763c6b527aee0d0f9724766a1",
      "csv": "40b365180dc0c70dbcf52f42a262fe150acdb175"
    },
    {
      "project": "Math",
      "json": "363ef26e97ed6f47dfa51dcf78392d3b4e757b22",
      "csv": "9e4202dc59d2eeef6bf239f4841198ccce9cc81d"
    },
    {
      "project": "Closure",
      "json": "e1f6c011446d023840b6867a22cf048aed8f8638",
      "csv": "1efbfde335138e719a30d659e41b36e23ee403c3"
    }
  ],
  "independent": [
    {
      "project": "Chart",
      "revisions": 20,
      "labelAppearances": 86,
      "distinct": 86,
      "minimum": 35,
      "mandatory": 22,
      "optima": "8915860800",
      "overlapEqual": 0,
      "coupled": 0,
      "maxCoupled": 0,
      "csvMatches": true
    },
    {
      "project": "Lang",
      "revisions": 61,
      "labelAppearances": 465,
      "distinct": 118,
      "minimum": 76,
      "mandatory": 70,
      "optima": "868725",
      "overlapEqual": 0,
      "coupled": 1,
      "maxCoupled": 2,
      "csvMatches": true
    },
    {
      "project": "Time",
      "revisions": 23,
      "labelAppearances": 212,
      "distinct": 71,
      "minimum": 37,
      "mandatory": 17,
      "optima": "11202105600",
      "overlapEqual": 18,
      "coupled": 0,
      "maxCoupled": 0,
      "csvMatches": true
    },
    {
      "project": "Math",
      "revisions": 104,
      "labelAppearances": 588,
      "distinct": 166,
      "minimum": 131,
      "mandatory": 115,
      "optima": "7620480",
      "overlapEqual": 0,
      "coupled": 2,
      "maxCoupled": 4,
      "csvMatches": true
    },
    {
      "project": "Closure",
      "revisions": 103,
      "labelAppearances": 1558,
      "distinct": 290,
      "minimum": 167,
      "mandatory": 122,
      "optima": "506113729373952000000",
      "overlapEqual": 0,
      "coupled": 2,
      "maxCoupled": 8,
      "csvMatches": true
    }
  ]
}
```
