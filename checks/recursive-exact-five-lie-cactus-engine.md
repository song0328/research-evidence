# Recursive exact recovery with five substituted answers — independent audit, 2026-12-24

## Result and scope
On a fixed connected simple cactus, recover all unknown binary vertex labels up to global complement by unit-cost repeated XOR queries on existing edges, with at most five adversarial substituted replies across the ENTIRE transcript. Let an auxiliary cactus have dimension D, B blocks and exact five-lie optimum K attained after a nonadaptive independent basis prefix. If 2D+3B>5, set p=K−D−4. Append two independent p-cycles at articulation vertices. Exact optimum is 7p+D+4, with the same basis-compatible property. A q-cycle starts at K=6q−1; q=3 gives 17→83→425→2147 without a new search at each generation. Exact recurrence p_next=5p+2. This does not claim arbitrary cactus exactness at five lies, physical data, or independently causal AI effect.
 
## Independent root audit
- Checked product edge-signature independence, single-cycle onehot lower, all-odd qualification and star/rank-lock proof (arbitrary interleavings; no invalid sum of separate witness paths). For b5, minimum truthful qualification is 3(D+B); p≥2D+3B+1 and p≥5H+1, hence p≥11. New lower 7p+D+4 is genuinely an inherited exact-K input.
- Verified residual Q1/Q2/Q3 and all upper cases A/B/C including three-tier d1, two- and three-bit pattern distance separation, every mismatch response and handoff, and twice-even auxiliary restore. Crucial: qualification conditions ensure p−3≥B+1 and D+1, not just asymptotics.
- Verified truncation at K−(5−r), including previously erroneous independent basis observations: if two worlds remain r-feasible, any common future suffix of length≤5−r keeps both 5-feasible. This contradicts exact policy correctness, including path-specific early termination. Thus G_r≤p+r−1 after the basis; optional stronger two-world alternating-suffix bound is separate.
- Fresh executable policy tests with different fixed seeds and independent parity-belief convolution (DP counts all feasible even words by exact accumulated disagreement, then convolves the three factors; accepts only singleton world). 25,000 new p11 q3, seed 96351, worst83; 20,000 p16 q4, seed714617, worst119; 20,000 p21 q5, seed367833, worst155; no failures. These are fresh actual query transcripts, not independent full policy implementations or exhaustive all five-lie global schedules.
- Independently tested 1,601,952 branch-budget and dominance inequalities over D≤70, admissible block counts and weights; no failures. In the matched-copy terminal subroutine, 105 symmetry-representative mismatch profiles at p=11,16,21,57,287; independently enumerated 1,806,924 pair candidates and traversed 650 legal guard states while counting shared errors and abstract auxiliary restoration caps; zero failures. Thus unlike unconditionally triple-scanning an inconsistent prefix, matched-copy conditions explicitly preserve terminal feasibility.
- Author first-generation all <=3 over83 positions and all <=5 in first35, 100,000 translated traces; conditional g2 auxiliary-only actual lift 95,368 schedules. Distinct from root's fresh 65,000 translated replays. No full outer-error g2 computational coverage claimed; infinite recurrence follows from analytic proof.
- Closest primary prior: Butler–Mao–Graham, How to play the Majority game with a liar, https://fanchung.ucsd.edu/ron/papers/pre_liar.pdf and Dagan et al., The Entropy of Lies, https://www.cs.toronto.edu/~yuvalf/Lies.pdf. Graph parity and lie-detection prior credited, distinct fixed-edge exact full-reconstruction objective. Limited independent primary search, historical priority unconfirmed.
- Mathematical lineage only: prior exact b3 strategy's typed interfaces and qualification rank-lock inspired the new five-lie proof; independent AI causal experiment remains deferred. No claim of arbitrary odd b recursion.

## Detailed proof and scope of auxiliary modules
The following proof modules are included with their original author-era scope labels, superseded only by the full checked proof above. The earlier partial statements are not counted as additional independently solved problems.

# Recursive exact five-lie cactus proof engine: full candidate theorem
Author mathematical freeze, 2026-12-24. Original preliminary packet; independently reviewed above. This extends the earlier recursive exact b3 engine by genuinely new threshold guards, truncation, and three-tier correction; does not assert all cactus b5.  Prior exact model and all-odd qualification rank-lock lower retained.

## Statement
Known connected simple cactus, fixed unknown binary vertex labels modulo complement. Repeatable unit-cost existing edge XOR queries, at most FIVE substituted answers across the entire adaptive transcript. Blocks are independent even-parity vectors of cycle length l (bridge effective length2, duplicate physical query). Auxiliary cactus C has D=sum free dimensions (l−1), B blocks, H=max free dimension. Assume its exact worst-case five-lie optimum K is attained by a basis-compatible strategy: first one query per fixed basis edge (omit one per cycle; bridge once), then adaptive continuation within K including these D. Assume 2D+3B>5. Set p=K−D−4. Join two new p-cycles at arbitrary articulation vertices of C (no extra bridge). Then
 K_new=7p+D+4, D_new=D+2p−2,
 and an attaining strategy is again basis-compatible.
Prior all-odd lower A_b+b=3(D+B)+5 and D+5H+5 give p>=2D+3B+1 and p>=5H+1. Hence p>=11: if B>=2 then D>=B; if B=1 then D=H>=2. Prior general auxiliary-product qualification lock (b=5) gives exactly K_new>=7p+D+4. This note supplies matching upper; independent lower is in proof-evolution-auxiliary-product-rank-lock.md.
All auxiliary subroutines count earlier errors. No separate per-block budgets.

## Restore and typed prior modules
Write G_r for small auxiliary continuation from already-read bases and global remaining cap r. Old G0=0, G1<=B+H, G2<=B+max(D+2,2H+1), G3<=max(D+2B+H+2,3H+B+2) (see corrected mixed-tier note). Balance implies G1<=p, G2<=p−2, G3<=p. New general robust-policy truncation lemma: if a correct policy works with cap b and at most K queries, after at most K−(b−r) under cap r<=b its feasible-world set under r is singleton (or earlier terminal). Otherwise two r-feasible worlds at that depth can extend through any same answer suffix of at most b−r, remain b-feasible, and force identical terminal under original policy, contradiction. This applies to inherited basis-compatible K since prefix D is already recorded. Consequently G_r<=p+r−1 for r=0..5 (G0=0 stronger); particularly G4<=p+3,G5<=p+4. Computational feasibility check free in query-cost model; no runtime superiority claim. If stopping depth less than basis prefix use actual earlier terminal, not relevant here p>=11.

With additional large cycle first-even full report, previous small+even restore G1e=G1,G2e<=B+p+D+1<=2p−4,G3e<=2p+B+1. New G4e<=3p+3 from mixed-tier note. Q1(n)=onehot n candidates + small bases residual1, cost<=2n−1 provided n−1>=B+1,J (J<=D+1); other first-even clean. Q2(n)=onehot + small bases, optionally other first even, residual2 exact<=3n−1 under dominance G2e<=2n−2,G1<=2n−3,n−1>=B+1,J. Holds n=p,p−1. Q3(p) same other first-even residual3 gives<=4p−1 by previous b5 residual note. Q1 also valid n=p−2 (p−3>=B+1,D+1 from balance). Residual0 simply truthful singleton search n−1, aux bases baseline. Q1 on TWO independent p-onehots with small bases: scan one p once; if valid onehot, it is true (distinct onehots distance2), use Q1 on second + small bases. If invalid, one lie spent, correct first <=p−1 truthful singleton queries and second <=p−1, bases true. Cost<=3p−1. Works with one candidate set p−1 by restricting to same p and treating known impossible coordinate conservatively.

## Two auxiliary subroutines
(1) Other ODD first report with raw cap r<=4 (includes prior error in its first report), small bases, no other unresolved block. Correction Y odd; second full scan gives disagreement Z,d. Prior local cost e=d+2|Y\Z|. Claim raw odd restore O_r<=(r)p−1 (r=1,2,3,4).
 r=1: singleton exhausted, p−1.
 r=2: scan p; d0 singleton e2 exhausted, p−1; d1 only center singleton e1 residual1, G1; d2 two singleton e2 exhausted, one truthful query. <=2p−1 since G1<=B+H<=p−1.
 r=3: scan p; d0 singleton e2 residual1 Q1(p); d1 center e1 res2 vs outside singleton e3 exhausted, common j until first yes or3 no, center cap≤2 then G2, outside truthful; d2 two singleton e2 res1, repeat one bit until two agree, G1 if no extra error else baseline; d3 four odd subsets Z exhausted. <=3p−1.
 r=4: scan p; d0 singleton e2 residual2 Q2(p) no additional even; d1 center e1 res3 vs outside singleton e3 res1, common j until2 yes or4 no, center G3<=p, outside Q1(p−1) or truthful; d2 two favored singleton e2 cap2 vs outside singleton or triple containing both Z e4 exhausted. Query each of two observed coordinates 3 times. If exhausted type survives, both coordinate traces constant equal, favored unequal excluded (3 errors). Determine outside coordinate by <=p−3 truthful queries. Else favored two, repeat one distinguishing bit 5 more times, compute exact incurred errors, restore G2<=p−2. d3 four odd subsets Z cost3 res1, query each thrice, G1; d4 eight odd subsets Z exhausted, 3 truthful bits. All extra after p <=3p−1, e.g d2 <=11+p−2=p+9<=3p−1. 
(2) Other TWICE initially-even identical report, cap4. Actual correction empty cap4 or pair cap0. Scan p−1 coords until first positive. All zero excludes pair, restore small G4<=p+3; total<=2p+2. At first positive t, confirm until first no or four further yes. No after k yes => empty true, cap3−k, restore G3<=p (or smaller); cost t+k+1+p<=2p+3. Four yes excludes empty, true pair exhausted, second member among p−t unqueried by<=p−t−1; total<=p+3. Thus G4ee<=2p+3. Smaller cap<=3 makes twice-even report certainly true, restore G_r directly. 

## Main policy: nonadaptive initial prefix
Read both new cycles fully once and all small bases (cost2p+D). This prefix can be reordered to all basis reads then the two omitted large-cycle sentinels. Branch on parity (two odd, one odd, zero odd). All proofs below target total <=7p+D+4.

### A. Both first reports ODD
Scan first one's correction p (sunk3p+D, remaining4p+4). Its odd mask X, d=|Z|<=4 since other odd costs>=1. 
 d0: X singleton e2. Scan other correction p. Its discrepancy count d'<=3. If d'=0, both singleton e2 residual1 shared; two-onehot Q1<=3p−1, total p+3p−1. If d'=1, its center e1 (total3,extra cap2) vs outside e3 (total5 exhausted). Query common j until first yes or3 no. Yes after k no => its center known and first singleton+small bases residual2−k, Q2<=3p−1 (overbound smaller caps); total<=p+3+3p−1=4p+2. Three no => exhausted outside member and first singleton truthful <=2p−3, total<=3p. If d'=2, two inside singleton cost2 each, total4 cap1; majority one bit <=3; first singleton Q1<=2p−1, total<=3p+2. If d'=3, four odd subsets Z exhausted; 2 truthful bits then first singleton p−1, total<=2p+1.
 d1: X center singleton cost1, outside singleton cost3; triple cost5 impossible because other odd. Relative to minimum cost1 other, center cap3, outside cap1. Query common j until2 yes or4 no (<=5). Center after k no, other raw odd cap4−k; use O_{4−k}<=4p−1; total<=4p+4. Outside after a yes, both now singleton with shared residual1−a; Q1 on two (or truthful) <=3p−1, total<=3p+4.
 d2: two favored singleton patterns unequal e2 (cap2 beyond other minimum); outside singleton or triple containing both Z e4 exhausted beyond other min. Query each of two observed coords thrice. If exhausted candidate survives, pattern equal constant, favored unequal excluded; identify outside coordinate <=p−3 and other singleton <=p−1 truthful. Else two favored; repeat one bit 5 fresh queries to majority, other raw odd cap<=3, O3<=3p−1, total<=11+3p−1<=4p+4. 
 d3: four odd subsets of Z e3, cap1 beyond other minimum. Read 3 observed coords thrice; other odd raw cap<=2, O2<=2p−1; total<=2p+8.
 d4: eight odd subsets Z e4, exhausted beyond other minimum. Three truthful queries, then other singleton p−1, bases true.
All within4p+4. 

### B. Exactly one first report ODD
Scan its correction p (sunk3p+D). Other first-even and small bases unresolved. d<=5.
 d0: X singleton e2, residual3; Q3(p) incl other first-even <=4p−1.
 d1: prior frozen new mixed-tier guard theorem: center singleton e1 cap4, outside singleton e3 cap2, triple containing observed j e5 exhausted. Query j until3 yes or5 no. Five no => outside Q2(p−1) or smaller. Three yes with ≥1 no => center plus G3e or smaller. Three yes without no => center cap4 vs exhausted triples, scan p−2 outside until first positive, confirm until first no or four additional yes; no restores G3e or smaller, four yes identifies exhausted triple via remaining truthful singleton search. All-zero branch 3+(p−2)+G4e<=4p+4. Full proof in mixed-tier note.
 d2: X inside singleton (two unequal observed-bit patterns), e2 cap3; outside singleton (00) or triple containing both observed positions (11), e4 cap1. Query each of two positions 5 times. Repeated two-bit patterns differ in >=5 cross-type (budget sum4), favored-favored distance10>6, outside-type distance10>2, so unique observed-bit pattern recoverable by exact mismatch feasibility. Favored determines X, restore G3e<=2p+B+1; outside-triple type onehot outside p−2 cap<=1, other first-even clean, Q1<=2p−5. Total<=10+max(2p+B+1,2p−5)<=4p+4.
 d3: odd subset Z e3 cap2 vs even subset Z plus one outside e5 exhausted. Query each of 3 observed bits thrice: distinct same-parity patterns differ at least2 positions (6>4), cross-parity differ at least1 (3>2), exhausted unique patterns. True odd pattern identifies X, exact local discrepancy yields cap<=2 G2e; even pattern leaves outside index truthful <=p−4. Total<=9+max(G2e,p−4)<=4p+4.
 d4: eight odd subsets Z e4 cap1, read 4 observed positions thrice, G1; total<=12+p<=4p+4.
 d5: sixteen odd subsets Z e5 exhausted, 4 truthful bits.
 
### C. Both first reports EVEN
Scan second full copies one cycle at a time; stop this phase at first mismatch. Cases:
 C1 first mismatch on either cycle, d>=1. Sunk3p+D if first cycle, 4p+D if second; remaining4p+4 or3p+4 respectively. Unresolved other first-even or twice-even, accordingly. Actual correction X even relative initial report, e=d+2|X\Z|.
 d1: X empty e1 cap4, pair containing observed j e3 cap2, pair avoiding j e5 exhausted. Query j until3 NO or5 YES. Five yes after a no => only pairs containing j, onehot p−1, residual2−a; Q2(p−1), other twice-even clean if applicable, total<=7+3p−4=3p+3 (or smaller). Three no after k>0 yes => empty, residual4−k, other restore G3e (first-even) or G3 (twice-even), total<=7+max(2p+B+1,p) fits respective budget. Three no with no yes => empty cap4 or exhausted pair avoiding j. Scan p−2 outside positions until first positive. All zero eliminates pairs, then cost3+(p−2)+G4e<=4p+4 if first-even other, or 3+(p−2)+G4ee<=3p+4 if twice-even. First positive: confirm until first no or four additional yes. No eliminates pairs and leaves residual<=3; conservative bound cost3+(p−2)+4+G3e<=3p+B+6<=4p+4 (first-even) or replace G3e with G3<=p giving2p+5<=3p+4. Four yes excludes empty; exhausted pair with one outside partner, truthful search within p−1−t unqueried, cost<=p+5.
 d2: even subsets Z (empty or pair) e2 cap3, crossing pair with one outside e4 cap1. Repeat each observed position 5 times, same distance argument as B d2. Equal pattern identifies X and restore G3e or G3 (other twice-even clean); unequal leaves outside singleton Q1(p−2), other even clean. <=10+max(2p+B+1,2p−5) first-even, <=10+max(p,2p−5)<=3p+4 second.
 d3: even subset Z e3 cap2 vs odd subset Z + one outside e5 exhausted. Read each of 3 observed coords thrice, same parity-distance argument as B d3. Favored restore G2e or G2; outside exhausted truthful singleton search. <=9+max(G2e,p−4) first-even, <=9+max(p−2,p−4)<=3p+4 second.
 d4: eight even subsets of Z e4 cap1, read 4 coords thrice +G1. d5: sixteen even subsets exhausted, 4 truthful bits. All fit.
 C2 both second reports IDENTICAL to first even. Sunk4p+D. Now scan third full copy of both (2p), sunk6p+D. Actual correction either both center empty (cap5 before third), or one pair in one cycle (earlier cost4, cap1 before third); no two pairs possible. Let Z total positive mismatches across both cycles, d<=5. Both centers cost d; pair costs 4+|X triangle Z|.
 d0: pair impossible (distance2), both clean; small G5<=p+4.
 d1: candidate pairs contain unique observed position j, exhausted. Center cap4. Query j until first no or five yes. No after k=0..4 yes => center, cap4−k; total additional (k+1)+G_{4−k}<=k+1+(p+3−k)=p+4 by truncation. Five yes => pair actual exhausted, choose other member in same cycle among p−1, <=p−2, cost p+3.
 d2: if positives in different cycles, pair impossible, restore center G3<=p. Otherwise only pair Z cap1 and both center cap3. Query either observed position until2 no or4 yes. Two no after a yes => center, cap3−a, cost2+a+G_{3−a}<=2+a+p+2−a=p+4 by truncation. Four yes after a=0 or1 no => pair, cap1−a; a0 cost4+G1<=p+4, a1 exhausted cost5.
 d3: possible exhausted pairs within Z in same block; no same-block pair means center only. Otherwise center cap2. Query first two distinct observed positions, stopping on first yes. Both no exclude every pair (pair of 3 has at least one of first2); restore G2<=p−2. First yes at t<=2 restricts exhausted pairs to those containing this position. Confirm until first no or two further yes. No after k=0 or1 yes excludes every pair, center cap1−k; cost t+k+1+G_{1−k}<=t+k+1+p−k<=p+3. Two further yes exclude center; at most two exhausted pairs survive, one truthful bit resolves. Total<=5.
 d4,5: pair impossible (distance≥2), center only, G1 orG0.
All remaining <=p+4. This is why fully scanning both three times is safe ONLY following matched second reads; previously frozen obstruction used second mismatch that this policy intercepts.

## Recursion and scope
Every branch <=7p+D+4, rank-lock lower matches. Initial all-basis ordering preserved and exact new optimal strategy inherits basis-compatible property. New parameters p_next=K_new−D_new−4=5p+2. Start a single q-cycle q>=3, D0=q−1, B0=1,K0=6q−1 exact by prior single-block lower and fixed robust repetition (basis-compatible). Thus p_g=((10q−7)5^(g−1)−1)/2 for g>=1; D_g=q−1+(10q−7)(5^g−1)/4−3g; K_g=(3(10q−7)5^g−6q+17−12g)/4. q3: D0=2,K0=17; p1=11,K1=83; p2=57,K2=425; p3=287,K3=2147. Qualification condition increases at each step. No global b5 all-cactus exact classification.
Previous both-odd direct minimax on p3 d0,1,2,3 exact 11,11,9,8; p4 d2,3,4 exact12,9,6 (no small aux). All 5 d profiles p11 q3 literal guard-replay had 2299/869/616/132/88 worlds, zero failed handoffs. Full hosted executable policy for first lift p11,q3 now available; root independent audit remains. It implements actual world-query-answer simulation (not native shell), corrected Q3 guard to require exactly 2 yes and restored omitted parity bit in even r3. No mathematical proof change. Its small C3 restore uses direct fixed r extra parity-coordinate repeats from basis, tighter than generic bounds; the first executable does not execute g>=2; a distinct conditional lift replay described below does. It enumerates 95,368 all-zero position subsets of size<=3 among all83 calls, all 384,168 all-zero subsets size<=5 among first35 calls, plus 100,000 seeded translated worlds/positions size<=5. All pass, max83 in each (all-zero no-error transcript uses83). All top-level branch labels observed in seeded run, including bothodd d4, odd d5, both even first/second mismatch d5, and third d0..5. No exhaustive all-83-position five-error replay or native shell claim. No causal/physical/runtime claim.

## Stronger truncation lemma (not needed for theorem)
Actually K−2(b−r) suffices whenever that depth is nonnegative and reached after the basis prefix. If two worlds are r-feasible at this depth, extend through any remaining adaptive queries up to 2(b−r): on equal truthful bits answer that bit; on differing bits alternate which world receives an error. Both receive <=b−r further errors, so both are b-feasible at same terminal, contradiction. This is a general decision-tree pruning fact, not claimed new universal prior. Earlier weaker bound retained in proof. Scope negative: arbitrary one additional cut is not guaranteed. On single C3 basis-compatible fixed b5 schedule (coordinate counts total6,6,5), direct all binary transcripts at depths K−2(5−r) for r=0..5 have zero ambiguity, feasible counts 4,40,268,1512,7764,37608. At one less read r1..5 respectively ambiguity counts4,12,80,280,1008. r0 one-less remains unique. First r4 negative prefix answer mask29 at depth14 has distinct even worlds0 and5 both feasible under4. This verifies erroneous basis prefix included and demonstrates universal truncation boundary. No assertion of minimal cost for every particular fixed tree.

## Basis-ordered and generation-two conditioning controls
The separate basis-first executable orders C3's 2 basis reads, both C11's 10 basis reads each, then omitted sentinels. Repeated all 100,000 translated, 95,368 <=3 all positions, 384,168 <=5 first35 runs: ALL PASS max83. Generation-two conditional lift adds two actual C57 even vectors (first 56 bits ones then0; alternating 28 ones), all outer answers truthful. After the 22 inner basis reads, physically queries both outer cycles in basis-first order plus omitted sentinels and two further full scans, 342 outer calls. Checks all outer reports identical and even. Then resumes inherited inner algorithm, with its local positions remapped to actual global transcript positions (all inner F positions<=22 unchanged, later +342). Replayed all 95,368 <=3 inner schedules across all83 positions: ALL PASS worst425. This specifically exercises erroneous inherited basis prefix and concrete recursive continuation, not full g2 outer-error coverage. Code `proof-evolution-recursive-exact-five-lie-engine-lift-hosted.js`; basis code `...-basis-hosted.js`.
Closest primary prior rechecked: Butler/Mao/Graham, How to play the Majority game with a liar, https://mathweb.ucsd.edu/~ronspubs/10_04_liar.pdf (uses parity cycle detection in an adaptive pairing majority task), not exact reconstruction on a given cactus or the present recursive family. General bounded liar game prior Dagan et al. ITCS2021, The Entropy of Lies, https://drops.dagstuhl.de/entities/volume/LIPIcs-volume-185 (comparison queries and entropy), different menu/problem. No matching exact recursive cactus theorem surfaced in limited current primary search; no world-first assertion.


## Appendix A — lower-bound interface
# General auxiliary-product rank-lock and recursive strengthened lower
Frozen author proof composition, 2026-12-24. Extends odd-budget qualification lock from one small cycle to arbitrary finite binary-linear auxiliary subgame with known robust optimum. Mathematical lower only; no exact global upper for new recursive case. Root audit pending; no remote/public/paid/hardware/participant work.

## Abstract interface (precise model)
Auxiliary C is a finite binary linear space of dimension D, queried by a finite set of binary linear forms spanning its dual (repeatable unit cost; no operations mixing with other factors). All x in C possible; fixed unknown x; recover exactly with at most b adversarial substitutions shared globally. Let K be its exact minimax adaptive cost in isolation. Let A_C be the minimum possible number of truthful query instances needed to exclude every nonzero alternative with ≤b contradictions (i.e. minimum multiplicities r_j≥0 integer such that sum r_j ℓ_j(x)≥b+1 for every x≠0). Translation invariance makes same A_C at any truthful world. A_C is no-error qualification lower, not K or fixed robust cost.
Join two independent even-parity cycle factors of length p≥3 and this auxiliary C; allowed queries only one factor's existing coordinate/linear forms. For odd b=2t+1,t>=1, assume
  (1) K = D+p+b−1,
  (2) A_C−D > b.
Then exact adaptive worst-case for product is AT LEAST
  T+1, where T = a+P+D=(2t+3)p+2t−1+D,
  a=(t+1)p, P=(t+2)p+2t−1.
No assertion that T equals all prior lower bounds for every auxiliary; when it does, strict gain. No upper claim. This includes auxiliary one even q-cycle with K=(b+1)q−1, D=q−1, A_C=(t+1)q: balance gives p=bq−(b−1), condition t(q−2)>0 as prior theorem.
For auxiliary cactus factors, D=sum w, A_C=(t+1)(D+B_aux) from prior even cycle/bridge qualification formula; product independence established via edge cut/cycle signatures. Exact K can be previous verified theorem. This is a compositional theorem whose input is an exact stronger *subgame* result, not a black-box solver. Conditions are necessary to this derivation, not claimed necessary for all strict lower.

## Proof (all quantifiers, independent arbitrary interleavings)
Assume some deterministic exact strategy cap T (or zero-error randomized worst over coins, fix coins). Translate all factors' true word on original alltruth path to zero, preserving query responses modulo known flips and adversarial cost. Both large p-cycle factors must first qualify at some time (if not, alternate even word differs only in that factor, agrees with all but ≤b truthful prior replies). Qualifying minimum a per cycle, late odd attack P proven prior proof-evolution-three-lie-cactus.md. Order first qualifying large1 then second qualifying large2; auxiliary queries may happen anywhere, no assumption blocks processed sequentially.

At crossing of large2, let e≥a be already spent large1, c total large2 reads INCLUDING crossing, s prior auxiliary reads. Apply prior late-injection attack confined to large2 (pick a valid alternate continuation achieving ≥P local reads, all other factors fixed actual words). Earlier large1 ≥e; auxiliary terminal must have rank D, even if global lies all elsewhere: if its queried rows have rank<D, choose nonzero null vector in C, change auxiliary alone, preserve full adaptive transcript and same lie count. Thus ≥D actual auxiliary queries and at least s already made. Total≥e+P+max(D,s)≥a+P+D=T. Since strategy cap T, necessarily e=a and s≤D. No need that auxiliary qualifies before/after; attack witness valid for all other factors fixed. Each inequality from independent legal worst-case transcript, not assumption same answer path in every deduction.
On original alltruth path, if min qualifying count of large2≤t, c≥(t+2)p−2 (pair count threshold2t+2, one minimum and others complementary). At eventual truthful terminal, auxiliary must meet its own qualification A_C: otherwise alter only aux and survive <=b mismatches. Total≥a+c+A_C≥(2t+3)p−2+A_C=T+(A_C−D−b)>T by condition (2). Impossible. Thus large2 c has all edge counts>=t+1, crossing edge j grew t→t+1 (else already qualified), and some others exactly t+1. Write r=c−a≥0, z count of other edges with exactly t+1; z≥p−1−r and z≥1. Prefix immediately BEFORE qualifying query has e+a−1+r+s=2a−1+r+s actual reads. Large2 feasible candidate subset center allzero (cost0) and z leaves flip j and one minimal other edge (cost t+(t+1)=b, each exhausted). Query j common leaf-indicator, other selected edges singleton, all other constant on subset. Large1 can hold actual center.

Define d=rank of s auxiliary prior linear queries, d≤s≤D.
Restrict auxiliary actual to baseline zero, answer its future queries truthfully, hold large1 center. Residual star lemma with center b remaining and z exhausted leaves: adversary forces ≥z+b big queries on a legal path whose final world is a leaf (proof separately: common reply favors leaves until b+1 then center eliminated, singleton eliminate leaves until last then support last; final leaf's replies all truthful). On that SAME path, auxiliary needs at least D−d additional queries: if rank still<D, alternate auxiliary nonzero null vector matches ALL queried coordinates (previous and future truthful zeros) and can be combined with actual exhausted leaf, preserving full transcript and exactly b discrepancies. Product independence and no cross queries essential. Thus total≥prefix+(p−1−r+b)+(D−d)=T+s−d. Cap T forces s=d, so prior queried rows independent. This rank step handles preexisting repeated queries; no assumption of basis before proof.

Now separate restriction both large centers (truthful all future replies from them), allow auxiliary any valid world/lie pattern given s independent observed zeros. Remaining AUXILIARY query minimax >=K−s. Proof if continuation asked fewer for every legal world: construct standalone aux algorithm first asking these s fixed queries, for arbitrary observed response y (noisy allowed) choose x_y∈C with linear observations y (map surjective by rank s); translate actual unknown word and future responses by x_y, mapping prefix to zeros and preserving all mismatch counts. Simulate continuation, supplying both other factors truthful center replies for free. Translate output back. Total<K impossible. Thus on some aux legal path while large fixed truthful, ≥K−s further aux calls. Total≥2a−1+r+s+K−s=2a−1+K+r=T+r by balance(1); cap T implies r=0. Consequently z=p−1 exactly, prefix2a−1+s, remaining T−prefix=K−s. Two restricted lower bounds tight: aux-only K−s; big-star+aux-no-error free dimension z+b+D−s = p−1+b+D−s=K−s.
No halt possible (star leaves and center feasible). At this prefix:
- any next large query: answer center and restrict both large centers truthful thereafter. Auxiliary prior independent rows unchanged, no new aux clue, residual lower K−s unchanged; extra read spent, impossible under cap.
- any dependent auxiliary query (linear row in span prior independent observed rows): answer zero consistent with baseline. Big star unchanged, aux no-error remaining rank D−s unchanged, leaves+rank lower K−s still applies; extra read spent, impossible.
- only possible next query an independent aux row if rank s<D. Answer zero, preserving actual truthful allzero path, rank and query count increase1. Both tight residual lower bounds decrease exactly1 by same arguments, remaining allowance decreases1. No new large calls, star state unchanged. Forced invariant extends until s=D; then no independent aux query exists. Neither large nor dependent aux possible, cannot halt, contradiction. Every alltruth path step here legal; adversarial lower alternatives chosen after prefix are legal fixed words with at most b mismatches. This is rank-lock composition, not summing incompatible worst paths. Integral cost ≥T+1.

## Recursively stronger case at b=3
Use auxiliary proven exact rank-lock cactus [7,7,3] from proof-evolution-balance-three-lie-cactus.md. D=6+6+2=14, B_aux=3, K=39 exact (global hand lower39, generic pure upper39, native all schedules zero+3 translates, direct global39 SAT; prior direct38 cap not lower). A_C=2(7+7+3)=34, diff20>3. Balance p=K−D−b+1=39−14−3+1=23. Product graph pure cactus cycle lengths [23,23,7,7,3] (any articulation arrangement), W=2*22+14=58, B5, fixed F3=4W+3B=247.
T=2*23 + (3*23+1) +14=130. Prior all-odd scheduling a=126, k sorted [24,24,8,8,4], brackets [-20,4,-4,4,4], R4, A+R=130; largest-factor L=W+3*22+3=127. Thus prior combined lower exactly130; our theorem gives ≥131. This time auxiliary is itself a previously discovered strict counterexample, not merely a single cycle: its exact +1 was consumed to choose the next p.
Pure-cycle improved upper prior C=sum lengths63,A126,P23,R'=max(p_i+1−sum later p_j)=7 (second large:24−17), 3P−1−C=5, so ≤133. Current rigorous interval 131..133, NOT exact131. No solver sweep on 2^58 worlds. This is genuine second-generation improved lower from composition of the earlier rank-lock theorem; an upper refinement needed before next exact recursion.

## Independent controls
1. Exact algebra checked with JS BigInt (source code sibling). Auxiliary source prior q3 family exact K39 proven; previous tests not repeated. New recursive arithmetic verifies balance, A_C−D, T, old lower and prior upper exact integer.
2. Distinct auxiliary product using D=2 independent bridge bits, b3, K=4D+3=11 by prior Cartesian weighted theorem, A_C=4D=8 (every bit needs4 alltruth), D2; condition A_C−D=6>3, p=K−D−2=7. Product two length7 cycles +2 bridge bits, T=2*7+3*7+1+2=38, rank-lock≥39. Independent earlier equal-cycle+bridges exact theorem T=2rp+4m+max(3,p+1−3m)=28+8+3=39, matches. This case is positive control of general *product auxiliary* proof (not novel additional record; prior scheduling lower already39 for it).
3. Prior tiny residual star literal DP b1,3,5,7,z1..6 and rank-lock residual q3 profiles audited in odd-budget-qualification-lock-controls.js; exact subgame rank argument general linear surjectivity, no new finite sweep used. Implemented tiny independent literal candidate-discrepancy Bellman for auxiliary product D2 and prior independent basis s0,1,2 at balanced large-star prefix. Exact additional minimax respectively12,11,10 (memo11620,7888,5357), matching K−s+1, strictly above each individual restricted lower K−s. This is a direct test on a compound linear auxiliary, not another cycle. Code preserves actual outcomes.
4. Generalizing via K without exact or linear translation is unsafe: if prior queries dependent, arbitrary noisy transcript may not be translatable to zero; rank step explicitly proves independence. If auxiliary qualification gap A_C−D≤b, nonminimal large qualifying profile may fit T; this derivation fails at that case. If cross-factor queries exist, star adversary and noiseless rank obligations no longer independent. If auxiliary K only lower not exact, a strict lower can still be derived when ≥balance but exact recursion choice requires confirmed K. No claim all products or b even.
Prior primary Butler/Mao/Graham 2007 cycle parity liar paper credited as before, current graph full reconstruction and this auxiliary linear rank-lock distinct. Constructed mathematical family, no real graph dataset or hardware. No external writes or firstness claims.


## Appendix B — residual correction
# Odd b5 investigation: exact residual correction modules, and three-scan obstruction
Frozen author checkpoint 2026-12-24. Does NOT close full b5 recursive cactus. Positive reusable local modules for shared residual2 and3, exact negative to naïve uniform scan upper. General all-r coarse onehot composition in sibling note if separately frozen. Original preliminary status; see independent audit above. 

## Setting
Prior b3 recursive exact engine and all-odd rank-lock lower are frozen. For b5 (t=2), auxiliary cactus C of dimension D, B_aux=B, max block weight H, exact isolated robust K if known, balance p=K−D−4. Then prior K>=3(D+B)+5 and K>=D+5H+5 imply p>=2D+3B+1 and p>=5H+1. Qualification gap A_C−D=2D+3B>5 needed for rank-lock; single cycle q>=3 satisfies. Two new p cycles + auxiliary have strict lower T+1=7p+D+4, but no matching upper in this packet. For single q-cycle aux, K=6q−1,D=q−1,p=5q−4 (q3->p11, target83). Earlier generalized odd theorem proves ≥83, no exact. New modules aim to handle onehot correction states reached after odd report(s).

## Module model / lower
Main unknown index i in [p], repeatable singleton tests [i=j]. Independent auxiliary cactus with prior NOISELESS BASIS reads one per free dimension (omit one edge of each cycle, read bridge once), actual responses may be corrupted. Budget r shared across discrepancies in these existing auxiliary basis responses and all future reads, main initially no further discrepancy relative current normalized candidate list. Optionally OTHER large even-parity p-cycle with a first full EVEN report already observed, errors in that report also count within residual r. Want recover main and auxiliary actual worlds. All product combinations allowed, constrained only by global cap. Unit costs, past reads are sunk, "extra" counts future physical query instances only. Lower main alone exact p(r+1)−1 by prior exclusive singleton theorem: fix auxiliaries consistent with existing reports and answer their future queries truthfully, no help distinguishing main; all r available for main. For optional p report even, actual word exactly reported admissible, so lower still applies. If r<=1, optional other even report certainly true (distinct even words differ≥2), no extra queries needed there.

## Restoring auxiliary after main solved (known residual budget)
Use prior helpers in recursive b3 proof. D=sum w, B=#small blocks, H=max w, J=max_k(k+w_k) descending; small aux bases already present, no extra cost for them.
 residual0: all basis/report values truthful, infer omitted parity.
 residual1: complete B sentinels (one omitted edge/read repeated bridge), odd flag consumes sole lie, correct via ≤H noiseless singleton tests. Extra G1<=B+H; optional other first-even known true.
 residual2: complete B sentinels, if two flags both spent, noiseless correction ≤D; one flag remaining1, onehot correction ≤2H+1; zero flags prior b2 phase2 reread all small bases D and ≤2 mismatch repair. G2<=B+max(D+2,2H+1). If optional other p first-even report not yet certified, any auxiliary flag consumes a lie, other even cannot hide2 and is clean. Zero flags phase2 includes other p−1 basis rereads too. G2_even<=B+max(D,2H+1,p+D+1)=B+p+D+1 provided p>=H.
 residual3 with OTHER first-even report: use earlier asymmetric-three-lie-cactus proof's big-even branch ONLY, with other p report given, small bases present. Complete small sentinels. If flags among small, previous b3 correction (all three flag counts) ≤2S+H+2 total including initial, where S=p+D+B. If no flags, second scan other p first, if identical even certifies clean then small zero-flag b3; if discrepancy d1 center e1 use small b2 phase2, leaf exhausted etc; worst total≤max(2S+H+2,3p+D+B+1). Subtract already-read p+D, extra G3_even<=max(p+D+2B+H+2,2p+B+1). With p>=2D+3B+1,B>=1,H<=D, first term <=2p (since 2p−(p+D+2B+H+2)>=B−1); hence G3_even<=2p+B+1. This is valid conditional even-report upper, not claim aux combined global b3 exact. If no optional even block, generic small restoration no larger than with it (can virtually supply zero-report other if desired, but cost bound not needed to prove exact refined modules without other; b<=2 proof uses directly).
 All restore modules account past discrepancies and future shared cap. Sentinel query is fresh, not repeated copy of old answer.

## Positive result Q2: residual TWO exact for main + auxiliary bases
First scan every main singleton once, p calls, D_pos observed positive indices, d=|D_pos|<=3 under residual2. True index correction vector onehot. If actual i in D_pos, scan discrepancy d−1; if outside, d+1. Thus exact candidate strata; prior auxiliary discrepancies remain counted.
 d0: all p candidates have used one lie in this scan, residual1 remains globally. Invoke previous deferred-sentinel main+aux-bases r1 module (full-b2-cactus note), extra<=2p−1 provided p−1>=B+1 and p−1>=J (J<=D+1). Other initial-even, if any, clean since residual1.
 d1: center favored index cost0 residual2, p−1 other singleton leaves cost2 exhausted; all non-baseline aux worlds must pair center. Ask favored index until first yes or three no. Three no => center excluded, all leaves exhausted, locate among p−1 by ≤p−2 truthful singleton tests, aux baseline, extra<=p+1. Center after k=0,1,2 no replies => exact local e=k, residual2−k aux. Extra max(1+G2,2+G1,3) without other; replace G2 by G2_even if other present. Center reply is conclusive because leaves exhausted.
 d2: two observed positives, both cost1, others cost3 impossible. Distinguish by repeated singleton until two agree (<=3 calls). If no discrepancy in these checks, local e1 and aux residual1; if one discrepancy local e2, aux baseline. Extra<=max(2+G1,3), other even clean.
 d3: three positive candidates cost2 exhausted; ≤2 truthful singleton tests, all aux baseline.
Thus exact total p(r+1)−1=3p−1 if conditions p−1>=B+1,J; G2<=2p−2 (or G2_even for optional even block); G1<=2p−3; p>=2. In b5 balance regime p>=2D+3B+1, D+2B>3, these are satisfied even with other p first-even: B+p+D+1<=2p−2 iff p>=D+B+3, follows p−D−B>=D+2B+1>4. Lower main alone exact. This is a genuine shared cap module with residual2; no assumption every matching sentinel certifies all auxiliary basis under two lies.

## Positive result Q3: residual THREE exact including OTHER first-even p-cycle
Assume p>=2D+3B+1, p>=5H+1, D+2B>3, B>=1, aux small bases plus other full even p-report. (p>=5H+1 inherited b5 balance, sufficient; some inequalities need less.) Exact future cost 4p−1. First scan all p main singletons, d<=4. Candidate discrepancy d−1 inside, d+1 outside.
 d0: all p candidates cost1, normalize cap to residual2 on same main and auxiliary state. Q2 (incl other even) exact <=3p−1, total<=4p−1.
 d1: favored center discrepancy0 (residual3), p−1 others discrepancy2 (residual1). Query favored index until two yes (excludes all others, they can have at most one future yes) or four no (excludes center, cannot have four more errors). Stops ≤5 calls. If two yes after k=0,1,2,3 no => center actual, exact local e=k, restore aux cap3−k. k0 extra2+G3_even<=2p+B+3, plus initial p <=3p+B+3<=4p−1 since p>=B+4. k1 extra3+G2_even<=p+D+B+4, plus p <=4p−1 as 2p>=D+B+5. k2 residual1 other clean, prior G1, k3 no extra. If four no after a=0 or1 yes, center excluded; actual in p−1 others, local discrepancy2+a, remaining1−a shared. Other initially even clean (no residual2). If a0, deferred module r1 on p−1 candidates+small bases ≤2(p−1)−1 (condition p−2>=B+1,J holds from p big), total p+4+2p−3=3p+1<=4p−1. If a1 residual0, truthful search ≤p−2 and small baseline, total p+5+p−2=2p+3<=4p−1.
 d2: two observed positive candidates discrepancy1 residual2, every outside candidate discrepancy3 exhausted. Query each of two observed indices until first yes or 3 no of that index. If all six no, both observed candidates eliminated (would need3 lies), outside exhausted, identify from p−2 candidates by ≤p−3 truthful tests, aux baseline; total p+6+p−3=2p+3. If any yes, outside excluded (exhausted), true within two observed. Query one distinguishing bit 5 times (majority handles ≤2 remaining even ignoring earlier extra errors). At most11 extra checks; after true main recovered, compute actual discrepancies in ALL main repair replies plus initial1, so residual ≤2, then restore aux using G2_even upper (or smaller). Total<=p+11+B+p+D+1=2p+D+B+12<=4p−1 because p>=2D+3B+1 implies 2p>=D+B+13 when 3D+5B>=11; last from D>=B>=1 and D+2B>3 excludes only D=B=1. No assumption positive answer itself necessarily true before repeated checks.
 d3: actual among three observed positives, each discrepancy2 residual1. Other even report clean. Use onehot residual1+small aux strategy: general deferred upper max(2*3−1,3+B+1,3+J) (no p'=3 dominance needed) <=max(5,B+4,D+4), plus initial p <=4p−1 by p bounds. Could also use direct finite repeats. 
 d4: all four candidates equally discrepancy3 exhausted, noiseless <=3 calls, auxiliaries baseline.
All branches fit 4p−1, lower main alone exact. This positive module can handle a b5 cycle whose two identical ODD full reports imply one true correction index discrepancy2 and residual3, while another large p-cycle only has first EVEN report and small aux bases. Cost 3p+D (two scans of one, one of other, aux bases) +4p−1 <=7p+D+4 target. Do NOT claim this covers all b5 prefixes: other first-odd, or first-odd correction with d1 and true correction masks singleton/triple yield different states.

## Sharp obstruction to naive "three full scans both, then repair" b5 upper
For two new equal p cycles under b5 balance p>=11 (single aux q>=3 p=5q−4), suppose algorithm unconditionally completes 3 scans on BOTH new cycles and aux bases before deciding on earlier inconsistencies. Actual true allzero cycle words. First new cycle all replies0. In second, one coordinate j reports (0,1,1) across scans, every other coordinate allzero. Prefix uses2 lies in true center. Both FIRST full reports were even. Majority on second is odd at j.
Besides center allzero, for each k≠j alternative even word flip {j,k} has prior discrepancy4 (one wrong at j's first observation plus three wrong at k), hence residual1. Restrict to THESE p−1 leaves, other factors fixed actual zero. Query j is constant1 across leaves; each k singleton identifying leaf; other queries constant. By exact onehot residual1 theorem, at least 2(p−1)−1=2p−3 additional calls. Prefix already6p+D, total≥8p+D−3. Proposed rank-lock target+1=7p+D+4; gap p−7>0. For p11 q3 D2, naive route forces >=87 vs target83. This is a rigorous obstruction to that PRE-SCAN POLICY reaching target, not global counterexample: algorithm may intercept inconsistency before all three scans. Minimal condition for strict arithmetic gap p>=8; b5 balance smallest11. Thus cannot simply replace b3's two scans by three and claim recursive exact.
Residual-two naive sentinel trap: auxiliary triangle basis bits observed0,0; actual even word110 (two basis lies), omitted sentinel0 equals baseline000. Matching sentinel no longer proves baseline under residual2. Our Q2/Q3 use proper b2 phase2 or residual-aware restoration; prior residual1 shortcut invalid.
Other unclosed full b5 branch: initial odd report on main cycle, correction scan differs at precisely one j. Actual odd correction mask relative report can be singleton {j} prior discrepancy1 (residual4), singleton {k≠j} discrepancy3 (residual2), or triple {j,k,h} discrepancy5 (exhausted) because e=|S|+|S triangle D|=d+2|S\D|. Three mixed tiers 4/2/0, not prior onehot two-tier model. Need additional cross-block exact scheduling to close; no extrapolation from positive Q2/Q3.

## Exact controlled independent evidence
Native Python literal candidate model main p11, optional initially even report C11, auxiliary C3 with two basis bits previously observed allzero, other actual even word any with prior disagreement count <=r. Enumerate ALL feasible actual worlds: main index any, other baseline or one pair flip (higher even weight4 exceeds r2/3), aux any of 4 even triangle words; prior discrepancies = wt(other)+basis auxiliary differing bits. Every future substitution-position subset of size≤r−prior within proven module cap, dedup actual future query-answer traces per true world. Native code explicit policies and earlier restore branches, no actual graph sensor source (constructed proof subgame). No native global b5 replay claim.
Exit0:
 MOD 2 p 11 worlds 649 schedules 7161 distinct 3277 worst 32
 MOD 3 p 11 worlds 1859 schedules 195316 distinct 57903 worst 43
Matches exact lower 3p−1=32 and 4p−1=43 in refined module. Worlds include actual wrong auxiliary basis and first-even report; budgets counted jointly. No need runtime superiority claim.
Independent literal candidate-discrepancy minimax negative on non-dominant p3 main+other C3 first-even +aux bridge (effective length2, one basis read): r2 actual optimum10 (15 worlds,2531 memo) >main-alone8; r3 actual optimum14 (24 worlds,22474 memo) >alone11. Exact strong DP tests all actions; dominance gate not vacuous. For main+aux bridge without other even, p3 r2 exact8, r3 exact11; adding other even changes. Direct p4 residual2 target11 FALSE but no independent exact above, p4 r3 cap; do not promote.
Separate generic all-r coarse onehot upper can restore arbitrary linear auxiliary using its robust bound (see sibling note). It proves exact dominant onehot module at larger threshold but not practical b5 balance. 
Prior comparison Butler/Mao/Graham 2007 majority-game-with-liar primary cycle parity and odd syndrome credited; Dagan et al. ITCS2021 bounded liar general trees; prior onehot exact result and deferred sentinel b2. Constructed states not actual public graph/source fixture, no hardware or world-first claim. Full b5 rank-lock lower retained, upper unresolved. 


## Appendix C — mixed tiers
# b5 mixed-tier odd correction: exact conditional upper closes d=1 branch
Frozen 2026-12-24. Scope: two appended equal p-cycles and an auxiliary cactus with a known b5 exact, basis-compatible continuation K. Does not prove global b5 upper or any exact new full cactus. Strong literal minimax tiny controls and full logical handoff replay below. Prior donor Q2/Q3 and rank-lock theorem preserved.

## Model and assumptions
All queries repeatable existing-edge XOR, one unknown fixed vertex-bit world modulo complement, global at most FIVE substituted answers (not independent block budgets). Blocks independent even-parity words, bridges duplicate a single bit. Auxiliary cactus C: D free dimensions (=sum block weights), B nonzero blocks, H maximum weight, S=D+B, known exact isolated five-lie cost K and a basis-compatible optimal policy (one prior query on each basis edge in arbitrary fixed order, no other queries; policy still finishes within K including these D queries). Define p=K−D−4. Prior necessary lower yields p>=2D+3B+1, p>=5H+1; assume these and D+2B>3. Hence p>=11: B>=2 gives D>=B so p>=11; B=1 implies D=H>=2 and p>=11. Two appended p-cycles and C have prior rank-lock lower 7p+D+4. Here we close ONE upper branch only.

Sunk transcript: auxiliary C's basis queries; main p-cycle first full ODD report v and second full report differing exactly at index j; other p-cycle first full EVEN report u. Cost 3p+D. Main correction relative to v is an odd subset X. Prior local error cost e=|X|+|X triangle {j}|=1+2|X\{j}|. All candidates under cap5 are {j} (cost1,residual4); {k} for k!=j (cost3,residual2); {j,k,l} with k,l distinct other indices (cost5,residual0). Auxiliary previous discrepancies counted in these residuals, not erased. Future main query is membership in X, implemented by XOR with known v_j. Other relative to u is even subset.
Claim: this mixed-tier state has a policy using <=4p+4 additional queries; combined branch <=7p+D+4. Not claiming optimal exact mixed-tier value.

## Previously established restore bounds and new auxiliary cap4 guard
Auxiliary basis-only restore with r=0,1,2: G0=0, G1<=B+H, G2<=B+max(D+2,2H+1). Prior bridge-deferred b3 general upper gives basis-only G3<=max(D+2B+H+2,3H+B+2), including all-bridge case via direct coordinate policy. Its initial complete cycle reads may be reordered as all basis reads followed by the omitted cycle sentinels, because initial scan nonadaptive. For pure cycles, first term follows R'<=H+2; second after subtracting D from A+3P−1−C is 3H+B+2. For mixed cycles, R''<=H+2, first additional term after subtracting D is 3H+r+2<=3H+B+2 (r number of cycles); second is 2H+3+B<=D+2B+H+2 since D+B−H−1>=0. All bridge-only actual additional<=3D+3, D+2B+H+2=3D+3. Balance ensures G1,G2,G3<=p; G2<=p−2 as p−(B+D+2)>=D+2B−1>=3 and p−(B+2H+1)>=2(D−H)+2B>=2. G3 first term <=p because D+B−H−1>=0. For second, if B<=2H−1 then 3H+B+2<=5H+1<=p; if B>=2H then p>=2D+3B+1>=2H+3B+1>=3H+B+2. Thus G3<=p as required.
For r=4, use inherited basis-compatible *five*-lie strategy, counting only remaining queries <=K−D=p+4. Safe even though fewer lies than supported. No need to assume b4 optimum or simulate independent per-block lies.

If also other p-cycle first-even report given and no further reads, previous G1_even=G1 (even report cannot hide1); G2_even<=B+p+D+1 and G3_even<=2p+B+1. At r0 report clean. Q2 on p' singleton candidates costs <=3p'−1 provided p'−1>=B+1,J (J<=D+1) and G2_even<=2p'−2,G1<=2p'−3. When p'=p−1 these hold: p−2>=B+1,D+1; G2_even<=2p−4 iff p>=D+B+5, true from p−D−B>=D+2B+1>=5. Q1 likewise <=2p'−1 using same first inequality. These old exact modules count previous deviations.

NEW G4_even<=3p+3 including other initially even and small bases. Proof: scan all p other coordinates once (the first report is baseline u), record disagreement set Z with d=|Z|. If actual other correction Y is even, cost first+second = d+2|Y\Z|. Thus d<=4; handle cases:

d0: Y empty with cap4, or Y any pair with cap0. Query p−1 distinct coordinates until first positive. All zero implies Y empty (pair cannot fit omitted singleton), restore aux with G4<=p+4. Total additional <=p+(p−1)+(p+4)=3p+3. If first positive at t (1<=t<=p−1), candidate pair contains that coordinate and second member among p−t unqueried; all pairs exhausted. Query first positive coordinate until either first no or four additional yes. No after k=0..3 additional yes eliminates pair; baseline Y empty, exactly k+1 local new errors, residual 3−k. Cost <=p+t+k+1+G_{3−k}<=p+(p−1)+4+p=3p+3. Four yes eliminates Y empty (5 positive errors); pair exhausted, find second member in p−t candidates by <=p−t−1 truthful singleton reads, aux baseline. Cost p+t+4+(p−t−1)=2p+3.

d1: Z={h}; Y empty cost1/cap3, or pair {h,i} cost3/cap1. Query h until two no or four yes, <=5 calls. Two no eliminates pair; Y empty residual<=3, restore small G3<=p, cost<=2p+5<=3p+3. Four yes eliminates empty; remaining onehot pair member among p−1, cap<=1 plus small bases; Q1<=2p−3. Total<=p+5+2p−3=3p+2.

d2: Z={h,i}; Y empty or {h,i} cost2/cap2; crossing pair containing exactly one of h,i and an outside index cost4/exhausted. Query h,i each three times (six calls). If any crossing pair survives, the two-coordinate response is the same unequal vector three times. It excludes both empty and {h,i}, each would need at least 3 errors. Remaining exhausted pair member outside found with <=p−3 truthful singleton reads, aux baseline. Else only two Y candidates; resolve by 5 fresh repeated h queries (can reduce to2 by reusing first3, but conservative 5 used). Recover exact incurred local discrepancies and restore small G2<=p−2. Total<=p+max(6+p−3,11+p−2)=max(2p+3,2p+9)<=3p+3.

d3: even subset of Z only, 4 candidates, each cost3/cap1. Read each of its 3 positions thrice (9), majority gives Y, then aux G1<=p, cost<=2p+9<=3p+3. 
d4: even subset of Z only, 8 candidates, each exhausted. Three truthful reads plus parity recover Y, aux baseline, total p+3.
All cases preserve one shared cap. This conditional G4_even is a new bound, not full b4 exact. It crucially consumes an inherited basis-compatible b5 policy exactly where its continuation is available.

## Solve main mixed correction state
Query j until three yes or five no, maximum7 calls.
- Five no after a=0,1,2 yes: {j} and triples eliminated; actual singleton among p−1 outside positions with exact local correction error cost 3+a, residual2−a. If a0, Q2(p−1) including other first-even gives 3p−4 more, total 5+3p−4=3p+1. If a1, other clean and Q1<=2p−3, total<=2p+3. If a2, exhausted truthful singleton find <=p−2, total<=p+5. All <=4p+4.
- Three yes after k=1,2,3,4 no: outside singleton excluded (would need3 fresh lies), triple exhausted excluded by any no; actual {j}, residual4−k. Restore G3_even or smaller. At worst k1 cost4+2p+B+1 <=4p+4; e.g. G2_even<=2p−4, G1<=p; k4 spent. 
- Three yes without no: actual {j} cap4 or exhausted triple {j,k,l}. Query p−2 distinct outside positions (all but one) until first positive. All zero eliminates triple; actual main {j}, aux/other restore new G4_even. Total 3+p−2+3p+3=4p+4 exactly. On first positive at t, surviving triples all contain this index and second member among p−1−t unqueried. Query this positive position until first no or four further yes. No after h=0..3 extra yes eliminates triple, actual {j}, residual3−h. At most 3+t+h+1+G_{3−h,even}<=3+(p−2)+4+(2p+B+1)=3p+B+6<=4p+4 since p>=B+2. Four yes excludes {j} (5 new local errors); true triple exhausted, locate remaining member by <=p−2−t queries, all auxiliaries baseline. Cost <=3+t+4+p−2−t=p+5. 
Thus every admissible mixed-tier answer prefix fits 4p+4. It resolves the specific hardest d1 branch from the previous packet under the stated inherited basis-compatible condition, but not full b5 scheduling (multiple initial odd reports; other correction masks d2–5; other steps and recursive basis-compatible preservation still need proof).

## Independent actual controls
Hosted JS exact literal world-discrepancy Bellman minimizing worst query count over ALL p main membership tests and optionally all p other tests. For tiny main-only p=2,3,4,5,6 exact optimum 7,10,13,16,19 (candidate worlds2,4,7,11,16; memo60,383,2058,10294,49733). p3 with other initially-even exact13 (13 worlds,6990 memo), >main alone10. No inference general formula from values. 
Separate literal guard-replay script enumerates ALL 1189 feasible joint worlds for p11 + C3 auxiliary (2 reported basis zeros), with prior discrepancies including main d1 and other first-even. Traverses every legal answer prefix until typed restore/onehot/noiseless handoff, checks remaining actual main/other value where claimed, shared remaining budget and conservative suffix costs (rather than relying on policy's declared candidate model). All handoffs PASS, maximum budget 47 under 48 available (uses single-small-cycle fixed restoration cap r*q, even tighter than inherited p+4). Script preserves actual counts and checks all branches. This is independent logical state replay, not native shell or full terminal trace of every delegated Q1–Q3 subpolicy. Strong literal DP tiny controls independent. No causal, hardware, timing, or global b5 assertions. Prior same as frozen b5 residual modules; no priority claim.


## Reproduction: root independent parity-belief checker wrapped around author's policy
Run with Node.js. The policy code is shared with the original author; the belief DP and fresh seeds are independent. No exhaustive global enumeration is represented by the fresh runs.
```js
function belief(hist, lengths, cap){
let acc=Array(cap+1).fill(0);acc[0]=1;
for(let b=0;b<lengths.length;b++){
 const cost=Array.from({length:lengths[b]},()=>[0,0]);
 for(const [j,a] of hist[b]){cost[j][a^1]++}
 let tab=[Array(cap+1).fill(0),Array(cap+1).fill(0)];tab[0][0]=1;
 for(const c of cost){const next=[Array(cap+1).fill(0),Array(cap+1).fill(0)];
 for(let k=0;k<=cap;k++)for(let parity=0;parity<2;parity++)for(let x=0;x<2;x++)if(k+c[x]<=cap)next[parity^x][k+c[x]]+=tab[parity][k];
 tab=next;}
 const n=Array(cap+1).fill(0);for(let i=0;i<=cap;i++)for(let j=0;i+j<=cap;j++)n[i+j]+=acc[i]*tab[0][j];acc=n;
}return acc.reduce((a,b)=>a+b,0);}
function run(p=11,q=3,N=10000,seed=20261224){
const pc=x=>{let n=0;while(x){x&=x-1;n++}return n}, idx=(x,n)=>Array.from({length:n},(_,i)=>i).filter(i=>x>>i&1), full=n=>Array.from({length:n},(_,i)=>i);
let rng=seed>>>0;const rand=n=>{rng^=rng<<13;rng^=rng>>>17;rng^=rng<<5;return (rng>>>0)%n};
let cov={},worst=0,fails=[],count=0,maxWitness=null;
function sim(W,F){
let hist=[[],[],[]],known=[null,null,null],n=0,labels=[];
const hit=k=>{cov[k]=(cov[k]||0)+1;labels.push(k)};
function ask(b,j,v=0){let a=((W[b]>>j)&1)^(F.has(n+1)?1:0);n++;hist[b].push([j,a]);return a^((v>>j)&1)}
function scan(b,js,v=0){let x=0;for(let j of js)x|=ask(b,j,v)<<j;return x}
function set(b,x){if(known[b]!=null&&known[b]!==x)throw Error('overwrite');known[b]=x}
function err(b,x){return hist[b].reduce((s,[j,a])=>s+(a!==((x>>j)&1)),0)}
function rem(){return 5-known.reduce((s,x,b)=>s+(x==null?0:err(b,x)),0)}
function aux(r=rem()){if(known[2]!=null)return;if(r<0)throw Error('cap');for(let j=0;j<q;j++)for(let a=0;a<r;a++)ask(2,j);let cand=[];for(let x=0;x<1<<q;x++)if(pc(x)%2===0&&err(2,x)<=r)cand.push(x);if(cand.length!==1)throw Error('aux '+r+' '+cand);set(2,cand[0])}
function singleton(b,L,v){for(let j of L.slice(0,-1))if(ask(b,j,v))return j;return L.at(-1)}
function majority(b,j,v,r){let y=0,z=0;while(y<=r&&z<=r){if(ask(b,j,v))y++;else z++;}return Number(y>r)}
function guard(b,j,v,yN,nN){let y=0,z=0;while(y<yN&&z<nN){if(ask(b,j,v))y++;else z++;}return [y,z]}
function pat(b,Z,v,reps,types){let A=idx(Z,p), obs=[];for(let j of A)for(let i=0;i<reps;i++)obs.push([j,ask(b,j,v)]);let cs=types.filter(([x,r])=>obs.reduce((s,[j,a])=>s+(a!==((x>>j)&1)),0)<=r);if(cs.length!==1)throw Error('pat '+cs.length);return cs[0][0]}
function types(Z,par,r,otherR=null){let a=[];for(let x=Z;;x=(x-1)&Z){let cap=pc(x)%2===par?r:otherR;if(cap!=null)a.push([x,cap]);if(x===0)break;}return a}
function finish(b,x,v,other=null){set(b,x^v);if(other==null)aux();else even(other[0],other[1],rem(),other[2]||1)}
function q1(b,L,v,other=null){if(other){set(other[0],other[1]);other=null;} // first-even clean
 let t=-1;for(let i=0;i<L.length;i++)if(ask(b,L[i],v)){t=i;break;}
 if(t<0){set(b,v^(1<<singleton(b,L,v)));aux();return}
 let j=L[t],a=ask(2,q-1),base=hist[2].slice(0,q-1).reduce((x,[k,y])=>x|(y<<k),0);
 if(a!==pc(base)%2){set(b,v^(1<<j));let candidates=[];for(let x=0;x<1<<q;x++)if(pc(x)%2===0&&err(2,x)<=rem())candidates.push(x);if(!candidates.length)throw Error('sentinel');for(let k=0;k<q-1&&candidates.length>1;k++){let y=ask(2,k);candidates=candidates.filter(x=>((x>>k)&1)===y)}if(candidates.length!==1)throw Error('sentinel solve');set(2,candidates[0]);return;}
 set(2,base|(a<<(q-1)));if(ask(b,j,v)){set(b,v^(1<<j));return}set(b,v^(1<<singleton(b,L.slice(t),v)));
}
function q2(b,L,v,other=null){let Z=scan(b,L,v),A=idx(Z,p),d=A.length;
 if(d===0)return q1(b,L,v,other);
 if(d===1){let j=A[0],[y,z]=guard(b,j,v,1,3);if(y)return finish(b,1<<j,v,other);return finish(b,1<<singleton(b,L.filter(k=>k!==j),v),v,other);}
 if(d===2){let j=A[0];return finish(b,1<<(majority(b,j,v,1)?j:A[1]),v,other);}
 if(d===3)return finish(b,1<<singleton(b,A,v),v,other);
 throw Error('q2 d');
}
function q3(b,L,v,other){let Z=scan(b,L,v),A=idx(Z,p),d=A.length;
 if(d===0)return q2(b,L,v,other);
 if(d===1){let j=A[0],[y,z]=guard(b,j,v,2,4);if(y===2)return finish(b,1<<j,v,other);let O=L.filter(k=>k!==j);if(y===0)return q1(b,O,v,other);return finish(b,1<<singleton(b,O,v),v,other);}
 if(d===2){let pos=false;for(let j of A){let [y,z]=guard(b,j,v,1,3);if(y){pos=true;break;}}if(!pos)return finish(b,1<<singleton(b,L.filter(k=>!A.includes(k)),v),v,other);return finish(b,1<<(majority(b,A[0],v,2)?A[0]:A[1]),v,other);}
 if(d===3)return q1(b,A,v,other);
 if(d===4)return finish(b,1<<singleton(b,A,v),v,other);
 throw Error('q3 d');
}
function pairStar(b,v,r,L,other){ // empty center vs exhausted pairs fully in L, r=4
 for(let j of L.slice(0,-1)){if(ask(b,j,v)){let [y,z]=guard(b,j,v,4,1);if(z)return finish(b,0,v,other);return finish(b,(1<<j)|(1<<singleton(b,L.slice(L.indexOf(j)+1),v)),v,other);}}
 return finish(b,0,v,other);
}
function even(b,v,r,times=1){if(r<2||times===2&&r<4){set(b,v);return aux()}if(times===2)return pairStar(b,v,4,full(p),null);
 let Z=scan(b,full(p),v),A=idx(Z,p),d=A.length,L=full(p).filter(j=>!(Z>>j&1));
 if(d===0){if(r===4)return pairStar(b,v,r,full(p),null);return finish(b,0,v);}
 if(d===1){if(r===2)return finish(b,0,v);let j=A[0],[y,z]=guard(b,j,v,r, r-2); // r3: 3yes/1no; r4:4yes/2no
  if(z===r-2)return finish(b,0,v);if(r===3||z)return finish(b,(1<<j)|(1<<singleton(b,L,v)),v); // residual<=0 if r3 or r4 one contrary no
  return q1(b,L,v^(1<<j),null);
 }
 if(d===2){if(r===2)return finish(b,ask(b,A[0],v)?Z:0,v);if(r===3)return finish(b,majority(b,A[0],v,1)?Z:0,v);
  let x=pat(b,Z,v,3,types(Z,0,2,0));if(pc(x)%2)return finish(b,x|(1<<singleton(b,L,v)),v);return finish(b,x,v);
 }
 if(d===3){if(r===3){let x=scan(b,A.slice(0,-1),v);if(pc(x)%2)x|=1<<A.at(-1);return finish(b,x,v);}let x=pat(b,Z,v,3,types(Z,0,1));return finish(b,x,v);}
 if(d===4){let x=scan(b,A.slice(0,-1),v);if(pc(x)%2)x|=1<<A.at(-1);return finish(b,x,v);}
 throw Error('even d '+r+' '+d);
}
function odd(b,v,r){let Z=scan(b,full(p),v),A=idx(Z,p),L=full(p).filter(j=>!(Z>>j&1)),d=A.length;
 if(d===0){if(r===2)return finish(b,1<<singleton(b,full(p),v),v);if(r===3)return q1(b,full(p),v);return q2(b,full(p),v)}
 if(d===1){let j=A[0];if(r===2)return finish(b,Z,v);let[y,z]=guard(b,j,v,r-2,r);if(y===r-2)return finish(b,Z,v);if(r===3||y)return finish(b,1<<singleton(b,L,v),v);return q1(b,L,v)}
 if(d===2){if(r<=3)return finish(b,1<<(r===2?ask(b,A[0],v)?A[0]:A[1]:majority(b,A[0],v,1)?A[0]:A[1]),v);let x=pat(b,Z,v,3,types(Z,1,2,0));if(pc(x)%2===0)x|=1<<singleton(b,L,v);return finish(b,x,v)}
 if(d===3){if(r===3){let x=scan(b,A.slice(0,-1),v);if(pc(x)%2===0)x|=1<<A.at(-1);return finish(b,x,v)}return finish(b,pat(b,Z,v,3,types(Z,1,1)),v)}
 if(d===4){let x=scan(b,A.slice(0,-1),v);if(pc(x)%2===0)x|=1<<A.at(-1);return finish(b,x,v)}
 throw Error('odd d');
}
function mixed(b,v,Z,other,par){let j=idx(Z,p)[0],L=full(p).filter(k=>k!==j),[y,z]=guard(b,j,v,par?3:5,par?5:3);
 let fav=par?y===3:z===3,k=par?z:y,center=par?Z:0;
 if(!fav){let a=par?y:z;if(a===0)return q2(b,L,v^(par?0:Z),other);if(a===1)return q1(b,L,v^(par?0:Z),other);return finish(b,(par?0:Z)|(1<<singleton(b,L,v)),v,other);}
 if(k)return finish(b,center,v,other);
 return pairStar(b,v^center,4,L,other);
}
function correction(b,v,Z,other,par){let A=idx(Z,p),d=A.length,L=full(p).filter(j=>!(Z>>j&1));hit('correct_'+par+'_'+d+'_'+other[2]);
 if(d===0)return q3(b,full(p),v,other);
 if(d===1)return mixed(b,v,Z,other,par);
 if(d===2){let x=pat(b,Z,v,5,types(Z,par,3,1));if(pc(x)%2===par)return finish(b,x,v,other);return q1(b,L,v^x,other);}
 if(d===3){let x=pat(b,Z,v,3,types(Z,par,2,0));if(pc(x)%2!==par)x|=1<<singleton(b,L,v);return finish(b,x,v,other);}
 if(d===4)return finish(b,pat(b,Z,v,3,types(Z,par,1)),v,other);
 if(d===5){let x=scan(b,A.slice(0,-1),v);if(pc(x)%2!==par)x|=1<<A.at(-1);return finish(b,x,v,other);}
 throw Error('correction');
}
function bothOdd(v,w){let Z=scan(0,full(p),v),A=idx(Z,p),d=A.length,L=full(p).filter(j=>!(Z>>j&1));hit('bothodd_'+d);
 if(d===0){let T=scan(1,full(p),w),B=idx(T,p);if(B.length===0){let X=scan(0,full(p),v);if(pc(X)===1){set(0,v^X);return q1(1,full(p),w)} // invalid onehot -> spent, choose truth
 set(0,v^(1<<singleton(0,full(p),v)));set(1,w^(1<<singleton(1,full(p),w)));return aux();}
 if(B.length===1){let[y,z]=guard(1,B[0],w,1,3);if(y){set(1,w^T);if(z===0)return q2(0,full(p),v);if(z===1)return q1(0,full(p),v);set(0,v^(1<<singleton(0,full(p),v)));return aux();}
 set(1,w^(1<<singleton(1,full(p).filter(j=>j!==B[0]),w)));set(0,v^(1<<singleton(0,full(p),v)));return aux();}
 if(B.length===2){set(1,w^(1<<(majority(1,B[0],w,1)?B[0]:B[1])));if(rem()===1+2)return q1(0,full(p),v);set(0,v^(1<<singleton(0,full(p),v)));return aux();}
 let x=scan(1,B.slice(0,-1),w);if(pc(x)%2===0)x|=1<<B.at(-1);set(1,w^x);set(0,v^(1<<singleton(0,full(p),v)));return aux();}
 if(d===1){let[y,z]=guard(0,A[0],v,2,4);if(y===2){set(0,v^Z);if(rem()===1){set(1,w^(1<<singleton(1,full(p),w)));return aux()}return odd(1,w,rem());}
 // outside onehot with residual <=1, other also onehot. scan first, then Q1 or truthful.
 let X=scan(0,L,v);if(pc(X)===1){set(0,v^X);if(y===0)return q1(1,full(p),w);set(1,w^(1<<singleton(1,full(p),w)));return aux();}
 set(0,v^(1<<singleton(0,L,v)));set(1,w^(1<<singleton(1,full(p),w)));return aux();}
 if(d===2){let x=pat(0,Z,v,3,types(Z,1,2,0));if(pc(x)%2===0){x|=1<<singleton(0,L,v);set(0,v^x);set(1,w^(1<<singleton(1,full(p),w)));return aux()}set(0,v^x);if(rem()===1){set(1,w^(1<<singleton(1,full(p),w)));return aux()}return odd(1,w,rem());}
 if(d===3){set(0,v^pat(0,Z,v,3,types(Z,1,1)));if(rem()===1){set(1,w^(1<<singleton(1,full(p),w)));return aux()}return odd(1,w,rem());}
 let x=scan(0,A.slice(0,-1),v);if(pc(x)%2===0)x|=1<<A.at(-1);set(0,v^x);set(1,w^(1<<singleton(1,full(p),w)));return aux();
}
function third(v,w){let Z=[scan(0,full(p),v),scan(1,full(p),w)],D=[...idx(Z[0],p).map(j=>[0,j]),...idx(Z[1],p).map(j=>[1,j])],d=D.length;hit('third_'+d);const vs=[v,w];function zfinish(b=null,x=0){set(0,v^(b===0?x:0));set(1,w^(b===1?x:0));aux();}
 if(d===0||d>=4)return zfinish();
 if(d===1){let[b,j]=D[0],[y,z]=guard(b,j,vs[b],5,1);if(z)return zfinish();return zfinish(b,(1<<j)|(1<<singleton(b,full(p).filter(k=>k!==j),vs[b])));}
 if(d===2){let[b,j]=D[0];if(D[1][0]!==b)return zfinish();let[y,z]=guard(b,j,vs[b],4,2);return zfinish(b,y===4?Z[b]:0);}
 if(d===3){for(let [b,j]of D.slice(0,2)){if(ask(b,j,vs[b])){let[y,z]=guard(b,j,vs[b],2,1);if(z)return zfinish();let L=D.filter(([k,i])=>k===b&&i!==j).map(a=>a[1]);return zfinish(b,(1<<j)|(1<<singleton(b,L,vs[b])));}}return zfinish();}
}
try{scan(2,full(q-1));let v=scan(0,full(p-1)),w=scan(1,full(p-1));v|=ask(0,p-1)<<(p-1);w|=ask(1,p-1)<<(p-1);let a=pc(v)%2,b=pc(w)%2;
 if(a&&b)bothOdd(v,w);
 else if(a||b){let i=a?0:1,u=i===0?v:w;correction(i,u,scan(i,full(p),u),[1-i,i===0?w:v,1],1);}
 else {let z=scan(0,full(p),v);if(z)correction(0,v,z,[1,w,1],0);else{z=scan(1,full(p),w);if(z)correction(1,w,z,[0,v,2],0);else third(v,w);}}
 if(belief(hist,[p,p,q],5)!==1)throw Error('independent belief not unique');
if(known.some((x,b)=>x!==W[b])||n>7*p+q-1+4)throw Error('wrong '+known+' actual '+W+' n='+n);
 if(n>worst){worst=n;maxWitness={W,F:[...F],labels,n}};count++;
}catch(e){fails.push({e:String(e),W,F:[...F],hist,known,n,labels});}
}
if(N<0){const W=[0,0,0], cap=N===-5?3*p+q-1:7*p+q+3;function ext(k,L){sim(W,new Set(L));if(L.length>=-N||fails.length)return;for(let j=k;j<=cap;j++)ext(j+1,[...L,j]);}ext(1,[]);}else for(let i=0;i<N&&!fails.length;i++){let W=[rand(1<<(p-1)),rand(1<<(p-1)),rand(1<<(q-1))];for(let b=0;b<3;b++)if(pc(W[b])%2)W[b]|=1<<((b===2?q:p)-1);let F=new Set;let r=rand(6);while(F.size<r)F.add(1+rand(7*p+q+3));sim(W,F);}
return {p,q,N,count,worst,maxWitness,cov,fails:fails.slice(0,1)};
}

for (const [p,q,n,seed] of [[11,3,25000,96351],[16,4,20000,714617],[21,5,20000,367833]]) console.log(JSON.stringify(run(p,q,n,seed)));
```
