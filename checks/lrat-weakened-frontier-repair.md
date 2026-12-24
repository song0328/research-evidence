# Proof frontier repair after physical input-clause removal

AI-assisted research, 24 December 2026. This is a scoped verified instance of LRAT repair, not a claim of general speed improvement or historical priority.

Source: [ACL2 LRAT public tests, exact revision 1b00e83](https://github.com/acl2/acl2/tree/1b00e83dc6c29d794f66e3693b8c42857a6749ba/books/projects/sat/lrat/tests), uuf-30-1. Original CNF blob c22b30b3d3f895b69b457cdde3a97daa5fcfd54c (127 input clauses, 30 variables); LRAT blob 1865236a5d61a4265defaff818094dc9b707c736. The source is linked, not copied. 

## Method and exact limit
An LRAT derivation uses a changing active formula. After physically removing a premise from its original input, an old RUP/RAT certificate may fail even if the weaker formula remains unsatisfiable. At a selected failing frontier, derive the removed clause locally by a finite branching proof: each branch leaf with an ordered unit-propagation conflict yields a RUP clause; two complementary children justify a RUP parent; keep the restored clause and delete local helpers. If the active clause multiset (including every opposite-pivot candidate for RAT) and clause identities under a bijection agree exactly with the old frontier, continuation of the verified old proof can be transported through that bijection. This is a conditional exact replay property, not a guarantee that the local derivation exists or is cheap.

## Actual checks
| Input premises physically removed | Input clauses | Local RUP additions | Whole repaired additions (RUP/RAT) | RAT groups | Deletion IDs | Final |
|---|---:|---:|---:|---:|---:|---|
| none (baseline) | 127 | 0 | 12 (10/2) | 7 | 117 | empty |
| 8 | 126 | 7 | 19 (17/2) | 7 | 123 | empty |
| 8 and 9 | 125 | 20 | 32 (30/2) | 7 | 135 | empty |

The single-premise repair has a leaf whose hints use clause 9; reusing it unchanged after removal of both premises is invalid. Instead derive the two clauses separately from the same actual weaker live database, using 7 and 13 RUP additions respectively. The original frontier has 63 live clauses; after the relevant old addition+deletion event it has 60. Both edited proofs recover exact corresponding 63 and 60 clause states under the identity mapping for preserved premises and the explicit bijection of shifted IDs. Complete independent ordered-literal JavaScript checking and a separate Python checker passed the edited proofs, including every opposing RAT candidate group. No official native LRAT binary run is claimed.

Reproduction approach: obtain the pinned input/proof. Index initial DIMACS clauses in original order, select least positive hint frequency and least ID (8, then 9). Physically remove selected clauses; keep a bijective ID mapping for remaining and newly derived clauses. Replay unaffected prefix until original learned clause 131. Reconstruct missing clauses by branch splits and ordered-UP witnesses at that live frontier. For single removal the branches split on 30, then 13 and 16 when needed. For double removal the first proof uses 30,13,24 instead; the second uses 25 and its conditional branches 30,13,12,9. Resolve complementary siblings via RUP, remove helpers, and resume the original suffix with translated IDs. Independent checker must reject missing/deleted hints, require exact active opposite-pivot candidates for RAT, and end with an active empty clause. These steps describe the certificate construction, not a complete downloadable proof package. The edited proof bytes are not copied here.

## Prior art and scope
- [Reeves et al., Propositional Proof Skeletons](https://www.cs.cmu.edu/~mheule/publications/proof-skeleton.pdf), §5.1: gap filling and proof stitching, including incremental calls and deletion precautions.
- [Fazekas et al., Certifying Incremental SAT Solving](https://kfazekas.github.io/papers/FazekasPollittFleuryBiere-LPAR24.pdf), pp.5–6: temporary weaken/restore and active/passive states in IDRUP/LIDRUP.
- [Efficient Certified RAT Verification](https://www.cs.cmu.edu/~mheule/publications/lrat.pdf): LRAT checking prior.

The scoped demonstration differs from merely restoring a temporarily inactive premise: the original clause is physically absent in the new input and must be logically derived. It also differs from trimming a proof under unchanged input. Local proof size is not shown minimal; complete proof regeneration remains a valid direct baseline, and no elapsed-time advantage or universal repair is claimed.
