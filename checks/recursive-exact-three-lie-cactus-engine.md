# Recursive exact three-lie proof composition: basis-compatible auxiliary grows itself
Mathematical theorem, 2026-12-24. Highest-priority synthesis of previous proof fragments. Independent audit supplied below. General conditional exact composition, and explicit infinite family. No all-cactus b3 claim, no b>=5 upper claim, no empirical/causal participant or physical measurement result, no public/remote/paid action. Source donors are previous rigorously proved finite pieces, not model ranking.

## Model
Known connected simple cactus, unknown fixed vertex bits modulo global complement. Unit-cost repeatable existing edge XOR queries, at most THREE total adversarial substitutions shared globally. Independent block signatures: cycle length l is even parity l-vector with dimension l−1; bridge bit dimension1 (equivalent even length2 duplicate coordinate uses same physical edge twice). Every product signature legal by root integration. Full exact minimax worst-case objective; deterministic (or zero-error randomized over worst coins). No cross-block query or independent lie budgets.
Auxiliary cactus C nontrivial, D=sum w=|V_C|−1, B=#blocks, H=max w, w=1 bridge or l−1 cycle. Its exact b3 minimax is K. Assume **basis-compatible** exact strategy: select fixed omitted coordinate in each cycle (bridge basis its one bit); can first query each of these D independent bits once in any fixed order, then run exact strategy whose total including these read instances ≤K. The initial D reads need not be truthful, all possible legal responses covered. This is a property of a robust strategy, not merely basis linear independence. We will prove preservation and start with single-cycle base.
Auxiliary qualification cost A_C=2(D+B) for truthful prefix (pair count≥4 cycles; bridge4). Assume A_C−D=D+2B>3, excludes only one isolated bridge with D=B=1, satisfied all single cycles q>=3 and subsequent recursion.

## Exact composition theorem
Set p=K−D−2. Join two additional cycle blocks length p to auxiliary (arbitrary articulation connections respecting cactus, no extra bridge unless counted in aux). Then new exact minimax
 K_new = 5p+D+2.
New dimension D_new=D+2(p−1), blocks B_new=B+2, and **basis-compatible exact strategy exists**. This permits use of newly derived exact theorem as auxiliary proof piece in next generation without new search.
Lower: previous general auxiliary-product rank-lock (preceding mathematical proof record) with b3, condition K=D+p+2 by definition, qualification gap satisfied. Its strict lower ≥a_p+P_p+D+1=2p+(3p+1)+D+1=5p+D+2. That proof handles arbitrary interleaving and forces global +1 when earlier scalar bounds tight, not limited to this upper.
Upper below independent constructive protocol with every branch bounded.
Prior universal auxiliary b3 lowers K>=A_C+3=2(D+B)+3 and K>=D+3H+3 (last qualification pair attack and largest single-factor restriction). Hence
  p>=D+2B+1, p>=3H+1.
In particular p>=3 and dominates each aux block. These inequalities are essential for cost checks; no asymptotic extrapolation.

## Local modules (all previous exactly proved and reassembled)
1. Aux basis transcript: read each cycle except one coordinate, bridge once; infer baseline even completion. Sentinel is omitted edge or repeated bridge. If residual0 (all global lies already spent elsewhere), bases truthful, no more needed. Residual1: complete all B sentinels; every flag odd means sole lie consumed; at most one flagged block, correction among its w+1 single flips (bridge2) via <=w truthful equality tests, others true. Extra G1<=B+H. If no flags all full even true. No lie reset.
2. Aux bases residual2: complete B sentinels. Two flags consume both lies, noiseless correction total <=D; one flag residual1, one-hot fixed correction <=2H+1; no flags, prior b2 phase2 basis rereads D and <=2 extra to resolve mismatches. Extra G2<=B+max(D+2,2H+1). Explicit prior b2 proof: all first reports valid even, baseline correct if no mismatches; two+ affected blocks implies initial clean; one block2 mismatch slots => two exhausted worlds, one truthful check; one slot => baseline discrepancy1, alternative2, <=2 checks. Applies bridge effective length2. 
If an additional NEW p-cycle already had full first-even report, unknown under same residual2, complete only aux B sentinels; it cannot itself flag until future scan, one/two aux flags mean other initial even clean. Zero flags phase2 includes that new cycle p−1 basis + aux D, plus2. Extra G2_even<=B+max(D,2H+1,p+D+1)=B+p+D+1, since p>=H and D>=H. If residual1 instead, this new first-even report necessarily true (cannot hide2), so use G1 alone for aux.
3. Dominant one-hot correction with residual1 and aux bases. Prior deferred-sentinel lemma (preceding mathematical proof record): query each of p candidate indices once until first positive, all no => residual lie spent in dominant, aux baseline, <=p−1 truthful tests, total2p−1. First yes at t yields sole zero-added-error main candidate, unqueried candidates each already spent residual. Query auxiliary sentinels in order. All match => aux baseline, one more query of favored main candidate, if negative all main candidates exhausted, truthful search <=p−t; total<=p+B+1. First differing sentinel at ordinal k => residual lie spent in that aux basis or sentinel, favored main candidate forced, all other auxiliary bases correct, <=w_k truthful basis rechecks, total<=p+k+w_k. Thus general upper max(2p−1,p+B+1,p+J), J=max(k+w_k)<=D+1. Here p−1>=D+2B>=D+2 and >=B+1, so both subsidiary terms <=2p−1. If an already first-even new cycle is present under residual1, it's true; no further action.
4. Useful bound G1<=p−1: B+H<=B+D<=p−1 from p>=D+2B+1. G2<=p+1: B+D+2<=p+1; for B+2H+1, if B<=H+1 then <=3H+2<=p+1 by p>=3H+1; else B>H+1 and D>=H+B−1, so p+1>=D+2B+2>=H+3B+1>=2H+B+1. Thus both terms fit. G2_even as above. These inequalities cover all positive D,B,H without silent equal-size assumption.

## Upper protocol: begin BOTH new cycles full, aux bases only
Initial cost I=2p+D. No adaptation within this initial sequence; new cycle reports parity even or odd. We classify number of new flagged odd cycles, not auxiliary flags (aux sentinel missing until needed).

### Two new flags
Each odd report consumed at least1 and at most3; with two flags total<=3 each EXACTLY1. Under one residual lie, true correction pattern for each is singleton (cannot have triple now). Read all p correction bits for both, cost2p. If either report not onehot (weight0 or2), residual lie spent inside correction scans; other report true, aux bases exact; restore invalid correction via <=p−1 truthful singleton tests. If both correction reports valid onehot, they are true (one substitution cannot keep onehot weight), aux residual1 still possible (including initial basis error), solve by G1<=p−1. Total<=I+2p+p−1=5p+D−1<K_new. No independent per-new-cycle remaining budget.

### One new flag
Call odd initial report v; other new full report even. Read ONE full correction scan z on odd cycle (p queries). Let d=number coordinates with z_j!=v_j. Candidate true correction mask S odd and size1 or3, exact local discrepancy after two scans |S|+|S triangle D| where D set mismatches and d<=3. Base cost I+p=3p+D. Four cases:
 d0: observed correction allfalse. Each singleton candidate discrepancy2, other new first-even true (cannot hide2 with residual1). Use module3 on p onehot candidates + aux bases, cost<=2p−1. Total<=5p+D−1.
 d1: center singleton at observed positive discrepancy1 residual2, others singly flipped leaves discrepancy3; no triple candidate. Query common correction index until center positive or three negative leaf replies. If all3 leaf, center excluded, locate one of p−1 exhausted leaves by <=p−2 truthful queries, local extra<=p+1. Other new even report and aux bases true. Total<=4p+D+1. If center after k=0,1,2 leaves, exact local discrepancy e=1+k, spent shared residual accordingly:
 - e1: common cost1, residual2, other new first-even and aux bases, solve by G2_even<=B+p+D+1. Total<=3p+D+1+B+p+D+1=4p+2D+B+2<=5p+D+2 since p>=D+B.
 - e2: common cost2, residual1, other new first-even true, solve aux G1<=p−1. Total<=4p+D+1.
 - e3: common3, all elsewhere exact; total3p+D+3<=K_new.
 d2: two singleton candidates at observed positive positions, both discrepancy2; query distinguishing bit until two same (2 if no further local error, then aux G1, other even clean; 3 if local e3, else all exact). Same costs e2/e3 as above with at most3 extra.
 d3: three singleton candidates (one at each observed positive) plus triple equal D, all discrepancy3. Two truthful coordinate tests distinguish the four odd length3 patterns (any one bit splits2/2, second separates). Other exact; total<=3p+D+2.
Thus all odd cases <=K_new.

### Zero new flags: second scan first new cycle, then second, stop on first nonidentical
Both initial reports even. A new cycle second scan gives d<=3 mismatches.
 d0: identical even report certifies true (any other even word differs in at least2 coordinates, each now read twice => at least4 errors; impossible), exact local e0. Proceed to next new cycle or auxiliary.
 d1: center = even baseline discrepancy1, leaves flip mismatch j and another edge, discrepancy3, as prior b3 zero-flag state. Ask common mismatch coordinate until center reply (after k leaf replies, e=1+k), or all three leaf-side then find one of p−1 exhausted leaves <=p−2 truthful. Counts same extra e1/e2/e3 or p+1 as one-flag d1. d>=2: all agreements true (wrong agreement costs2 additional >3), parity of differing slots yields two candidates if d2 (each discrepancy2, verify distinguishing bit until two agrees with 2/3 extra), four if d3 (already spent, 2 truthful bits). 
If first new cycle is first nonidentical, base I+p, all costs exactly as above for one-flag branch, other new initial even still not verified, so e1 uses G2_even; e>=2 other new even clean. Fits K_new.
If first cycle identical clean, second cycle scanned:
 - If second nonidentical, base I+2p=4p+D. No uncertainty in other new cycle. For e1 one common query then aux residual2 G2<=p+1, total<=4p+D+1+p+1=5p+D+2. e2 two extra (common2 or distinguishing two agrees) then G1<=p−1 => total<=5p+D+1; e3 three extra all aux bases exact, fits. Leaves branch p+1 extra, aux basis truthful, total<=5p+D+1. d3 two extra.
 - If second also identical clean: **all observed errors must be in aux bases or future aux queries**; neither new cycle has any discrepancy (proved by repeated-even argument). Remaining cap STILL THREE in auxiliary, not reduced by checking new cycles. Auxiliary basis pre-read exactly matches allowed initial prefix of its own exact K strategy; invoke its continuation from those actual basis responses. It uses <=K−D additional calls. Total I+2p+(K−D)=4p+K=5p+D+2. This is tight branch controlling recursion; prior exact subgame K is literally executed, not only used in arithmetic.
All cases upper equals prior lower.

## Preservation of basis-compatible property
The only initial sequence before any adaptive branch is read BOTH new cycles fully once and original aux bases. Reorder this nonadaptive set of distinct read instances: first read designated basis of each new cycle (omit one chosen coordinate each) and aux bases, in any fixed order; then complete the two omitted new-cycle sentinels. At this point same collection of outcomes as original initial prefix, perhaps permuted; parity/correction logic uses outcomes keyed by coordinate, not arrival time. For any legal global adversarial transcript under reordered prefix, there is identical assignment of observed values to original nonadaptive prefix positions with exactly same discrepancy count relative fixed world; all later adaptive choices unchanged, so correctness and worst cost bound preserved. This is **not** moving an adaptive query earlier or reusing cached outcomes; read instances truly executed once. Thus new strategy can start with basis of EVERY block and remain exact K_new in same scoped model. Proof works for any fixed basis omission and pre-read order compatible with aux strategy. This is the reusable interface required to invoke new product as next auxiliary.
New D_new=D+2(p−1), B_new=B+2, qualification gap D_new+2B_new>3 automatic. Therefore can iterate indefinitely.

## Explicit infinite recursive chain, no further discovery sweep
Base g=0 one q-cycle q>=3: exact isolated b3 K0=4q−1 (prior onehot shell lower; fixed schedule one edge3 others4), D0=q−1, B0=1. Fixed optimal schedule trivially permits pre-read basis (every coordinate read ≥3, reorder fixed calls at beginning). Qualification gap q+1>3. Start.
At generation g>=1 add two cycles length p_g=K_{g−1}−D_{g−1}−2. Exact K_g=5p_g+D_{g−1}+2, D_g=D_{g−1}+2(p_g−1), B_g=B_{g−1}+2. Consequently p_1=3q−2 and p_{g+1}=K_g−D_g−2=3p_g+2. Solve:
 p_g=(3q−1)3^(g−1)−1, g>=1.
 D_g=(3q−1)3^g−2q−4g, B_g=1+2g,
 K_g=2(3q−1)3^g−2q−4g+1 for g>=0.
 All fixed F_g=4D_g+3B_g. Example q3:
 g0 lengths[3], D2 B1 K11 F11;
 g1 [7,7,3], D14 B3 K39 F65;
 g2 [23,23,7,7,3], D58 B5 K131 F247;
 g3 [71,71,23,23,7,7,3], D198 B7 K415 F813.
For each g>=1 previously combined odd-scheduling + largest lower equals K_g−1: second new large's scheduling bracket gives a_p+P_p+D_aux=5p+D_aux+1=K_g−1. First new large smaller (extra positive suffix). Aux brackets contribution shifted by 4p (two new a=2p), prior aux scheduling lower <=K_aux−1 (for base single q, 3q+1<=4q−2 since q>=3; for g>=2 induction exact previous K−1). Thus aux term<=4p+K_aux−1=K_g−1. New largest factor lower D_new+3(p−1)+3=D_aux+5p−2=K_g−4. Rank-lock closes +1 each generation and exact strategy preserved. This is a concrete mathematical evolutionary chain: the prior exact subgame and its executable basis-compatible strategy enter the next theorem's hypotheses and continuation, rather than a sequence of unrelated numeric searches. No causal claim about model improvement or participant trial; proof artifact only. 
For general auxiliary cactus with known exact K but no known basis-compatible strategy, lower rank-lock still valid when balance holds, this upper may not apply. For b>=5 previous rank-lock lower only; no recursive exact claim beyond b3. No assertion all-cactus exact classification, no query budget results outside defined model.

## Independent controlled executable chain and inherited negative witness (native PASS)
No actual public graph fixture exactly matching lengths found; this is constructed mathematical family. Native Python implements recursive policy **from fixed basis-first prefix** across all blocks, then recursively fills two new sentinels, correction scan branches, b2/b1 aux modules and when both new cycles clean, invokes same stored auxiliary algorithm on prior basis responses. Base fixed schedule one omitted edge3, remaining edges4, decoder enumerates even word candidates within3. All reads are fresh query instances. Native source saved alongside note. No remote write or paid/hardware query.
Concrete worst branch and negative truncation witness: base q=3 exact11 fixed schedule, allzero actual, errors at positions {1,3,4} (three responses on first basis coordinate). First 10 reads compatible with allzero and distinct even word flipping first and omitted coordinate, each exactly3 mismatches; final read distinguishes alternative (4). At next generation, choose both new cycles truthful, and **lift** each previous auxiliary error-position t to absolute position 2(p−1)+t if t≤D (aux basis located after two new bases), otherwise 4p+t (aux continuation after both new full first+second scans). The new algorithm's clean-new-cycles branch invokes previous exact continuation, so old error transcript reproduced precisely with no extra lies. Therefore inherited schedule reaches new bound K, and truncating at K−1 leaves same two feasible global worlds (both new cycles center, distinct deepest base word), each discrepancy3. This is an explicit executable failure of "reuse previous lower/cut one read" for this strategy, not standalone proof all policies need K (global rank-lock lower independently supplies that).
Native output for lifted witness:
LIFT 1 lengths [7, 7, 3] D 14 K 39 errors [13, 31, 32] truncated 38 two feasible costs 3 3
LIFT 2 lengths [23, 23, 7, 7, 3] D 58 K 131 errors [57, 123, 124] truncated 130 two feasible costs 3 3
LIFT 3 lengths [71, 71, 23, 23, 7, 7, 3] D 198 K 415 errors [197, 407, 408] truncated 414 two feasible costs 3 3
LIFT 4 lengths [215, 215, 71, 71, 23, 23, 7, 7, 3] D 626 K 1275 errors [625, 1267, 1268] truncated 1274 two feasible costs 3 3
At every full transcript, native asserts correct decoded allzero word and alternative discrepancy4 after last read. No giant candidate enumeration; alternative explicit.
Independent controlled schedule replay on actual policy, no fixed fixture repeated sweep:
REPLAY 1 D 14 K 39 zero schedules 9920 distinct 5130 worst 39 holdout checks 63
REPLAY 2 D 58 K 131 zero schedules 14366 distinct 9040 worst 131 holdout checks 105
REPLAY 3 D 198 K 415 zero schedules 1441 distinct 1417 worst 415 holdout checks 147
g1 all possible subsets size<=3 of 39 answer positions on allzero (9920), dedup actual transcript counts. g2 all 9920 lifted auxiliary-only schedules plus 10,000 predeclared seeded random global ≤3-flip sets, all singleton positions and inherited tight witness, dedup schedules=14,366; not exhaustive all global 131-position subsets. g3 2000 predeclared seeded random ≤3-flip sets, all singleton positions and tight lift, dedup=1441. Every path exact decode and bound. Per generation one legal two-edge translated word per cycle, first10/last10 schedules + inherited witness (21 checks per cycle), exact trace equivariance asserted: choice indices identical, answers xor legal translation. g1 exhaustive zero-world thus all worlds by same equivariance reasoning (decision branches parity/relative correction and invariant candidate coordinate choice). g2/g3 partial controls, no exhaustive or direct minimax assertion at 2^58/2^198 worlds. No participant causal testing. Earlier independent star residual 24 checks, mixed product lock controls and direct [7,7,3] SAT39 remain strongest smaller baseline; 38 direct cap not mathematical proof. Full general recursive equality proven above by composition, tests sanity and actual implementation only.
Closest primary prior Butler/Mao/Graham 2007 majority liar paper https://mathweb.ucsd.edu/~ronspubs/10_04_liar.pdf parity and late injection credited; arbitrary-pair majority goal differs. Classical liar sphere-packing, error correcting code and parity queries credited. Prior proof donors in private notes: exclusive singleton exact all b, weighted Cartesian shared-budget repeat, b2 full cactus deferred sentinel, b3 odd-rank lock and equal/mixed conditional scan, auxiliary product lock. No exact recursive theorem located in prior searches; priority unconfirmed. No new external-public claims.


## Appendix: General auxiliary-product rank-lock lower
# General auxiliary-product rank-lock and recursive strengthened lower
Mathematical proof composition, 2026-12-24. Extends odd-budget qualification lock from one small cycle to arbitrary finite binary-linear auxiliary subgame with known robust optimum. Mathematical lower only; no exact global upper for new recursive case. Root audit pending; no remote/public/paid/hardware/participant work.

## Abstract interface (precise model)
Auxiliary C is a finite binary linear space of dimension D, queried by a finite set of binary linear forms spanning its dual (repeatable unit cost; no operations mixing with other factors). All x in C possible; fixed unknown x; recover exactly with at most b adversarial substitutions shared globally. Let K be its exact minimax adaptive cost in isolation. Let A_C be the minimum possible number of truthful query instances needed to exclude every nonzero alternative with ≤b contradictions (i.e. minimum multiplicities r_j≥0 integer such that sum r_j ℓ_j(x)≥b+1 for every x≠0). Translation invariance makes same A_C at any truthful world. A_C is no-error qualification lower, not K or fixed robust cost.
Join two independent even-parity cycle factors of length p≥3 and this auxiliary C; allowed queries only one factor's existing coordinate/linear forms. For odd b=2t+1,t>=1, assume
  (1) K = D+p+b−1,
  (2) A_C−D > b.
Then exact adaptive worst-case for product is AT LEAST
  T+1, where T = a+P+D=(2t+3)p+2t−1+D,
  a=(t+1)p, P=(t+2)p+2t−1.
No assertion that T equals all prior lower bounds for every auxiliary; when it does, strict gain. The separate recursive b3 upper is proved in the preceding section; this lemma itself is only a lower bound. This includes auxiliary one even q-cycle with K=(b+1)q−1, D=q−1, A_C=(t+1)q: balance gives p=bq−(b−1), condition t(q−2)>0 as prior theorem.
For auxiliary cactus factors, D=sum w, A_C=(t+1)(D+B_aux) from prior even cycle/bridge qualification formula; product independence established via edge cut/cycle signatures. Exact K can be previous verified theorem. This is a compositional theorem whose input is an exact stronger *subgame* result, not a black-box solver. Conditions are necessary to this derivation, not claimed necessary for all strict lower.

## Proof (all quantifiers, independent arbitrary interleavings)
Assume some deterministic exact strategy cap T (or zero-error randomized worst over coins, fix coins). Translate all factors' true word on original alltruth path to zero, preserving query responses modulo known flips and adversarial cost. Both large p-cycle factors must first qualify at some time (if not, alternate even word differs only in that factor, agrees with all but ≤b truthful prior replies). Qualifying minimum a per cycle, late odd attack P proven prior preceding mathematical proof record. Order first qualifying large1 then second qualifying large2; auxiliary queries may happen anywhere, no assumption blocks processed sequentially.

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
Use auxiliary proven exact rank-lock cactus [7,7,3] from preceding mathematical proof record. D=6+6+2=14, B_aux=3, K=39 exact (global hand lower39, generic pure upper39, native all schedules zero+3 translates, direct global39 SAT; prior direct38 cap not lower). A_C=2(7+7+3)=34, diff20>3. Balance p=K−D−b+1=39−14−3+1=23. Product graph pure cactus cycle lengths [23,23,7,7,3] (any articulation arrangement), W=2*22+14=58, B5, fixed F3=4W+3B=247.
T=2*23 + (3*23+1) +14=130. Prior all-odd scheduling a=126, k sorted [24,24,8,8,4], brackets [-20,4,-4,4,4], R4, A+R=130; largest-factor L=W+3*22+3=127. Thus prior combined lower exactly130; our theorem gives ≥131. This time auxiliary is itself a previously discovered strict counterexample, not merely a single cycle: its exact +1 was consumed to choose the next p.
Pure-cycle improved upper prior C=sum lengths63,A126,P23,R'=max(p_i+1−sum later p_j)=7 (second large:24−17), 3P−1−C=5, so ≤133. At the time of the lower-bound lemma, interval 131..133 was obtained; the preceding new recursive upper now closes it at exactly 131. This appendix is the historical lower proof. No solver sweep on 2^58 worlds. This is genuine second-generation improved lower from composition of the earlier rank-lock theorem; an upper refinement needed before next exact recursion.

## Independent controls
1. Exact algebra checked with JS BigInt (source code sibling). Auxiliary source prior q3 family exact K39 proven; previous tests not repeated. New recursive arithmetic verifies balance, A_C−D, T, old lower and prior upper exact integer.
2. Distinct auxiliary product using D=2 independent bridge bits, b3, K=4D+3=11 by prior Cartesian weighted theorem, A_C=4D=8 (every bit needs4 alltruth), D2; condition A_C−D=6>3, p=K−D−2=7. Product two length7 cycles +2 bridge bits, T=2*7+3*7+1+2=38, rank-lock≥39. Independent earlier equal-cycle+bridges exact theorem T=2rp+4m+max(3,p+1−3m)=28+8+3=39, matches. This case is positive control of general *product auxiliary* proof (not novel additional record; prior scheduling lower already39 for it).
3. Prior tiny residual star literal DP b1,3,5,7,z1..6 and rank-lock residual q3 profiles audited in odd-budget-qualification-lock-controls.js; exact subgame rank argument general linear surjectivity, no new finite sweep used. Implemented tiny independent literal candidate-discrepancy Bellman for auxiliary product D2 and prior independent basis s0,1,2 at balanced large-star prefix. Exact additional minimax respectively12,11,10 (memo11620,7888,5357), matching K−s+1, strictly above each individual restricted lower K−s. This is a direct test on a compound linear auxiliary, not another cycle. Code preserves actual outcomes.
4. Generalizing via K without exact or linear translation is unsafe: if prior queries dependent, arbitrary noisy transcript may not be translatable to zero; rank step explicitly proves independence. If auxiliary qualification gap A_C−D≤b, nonminimal large qualifying profile may fit T; this derivation fails at that case. If cross-factor queries exist, star adversary and noiseless rank obligations no longer independent. If auxiliary K only lower not exact, a strict lower can still be derived when ≥balance but exact recursion choice requires confirmed K. No claim all products or b even.
Prior primary Butler/Mao/Graham 2007 cycle parity liar paper credited as before, current graph full reconstruction and this auxiliary linear rank-lock distinct. Constructed mathematical family, no real graph dataset or hardware. No external writes or firstness claims.


## Appendix: Late odd last-qualification crossing lemma
## Theorem L: strengthened all-odd lower
For b=2t+1, t>=0 integer, set a_i=(t+1)(w_i+1), d_i=w_i, p_i=(t+2)(w_i+1)+2t-1; k_i=p_i-a_i=w_i+2t=w_i+b-1; savings s_i=a_i-d_i=t w_i+t+1. A_b=sum a_i=(t+1)(W+B). Sort blocks descending w (equiv k). Then exact lower
 T_b >= max( W+bM+b, A_b + max_i[k_i - sum_{j>i}s_j] ).
For b1 this equals previous exact formula (s_i=1,k=w). For b3 a_i=2(w_i+1), k_i=s_i=w_i+2, p_i=3w_i+4. For b>=3 unequal blocks only lower here, except equal-block b3 theorem below; do not claim matching all odd upper.

### Local residual lemma (stronger crossing obstruction)
Finite candidates center x and z>=1 leaves x^(j). One common query differs for center vs all leaves; z singleton queries each differ for one leaf vs center & others; other queries no information. Center discrepancy1 (remaining b−1 lies), each leaf discrepancy b (exhausted). Then at least z+b−1 further queries necessary, achievable by ask common query b times until center answer (then no leaf), or if all b leaf side, center excluded and locate leaf among z with z−1 noiseless singleton queries. Lower adversary answer common toward leaves until b-th such response, answer singleton away from leaf while ≥2 leaves survive (eliminate at most one), then if last leaf queried support it and keep supporting on later separating tests. If center eliminated on b-th common response with r leaves surviving, queries already ≥b+(z−r), then ≥r−1 more truthful singleton tests, total z+b−1. If singleton of last leaf queried first, g≤b−1 previous common answers, z−1 eliminated leaves. Answer toward last leaf so center now has 1+g+1 discrepancies, requires max(0,b−g−1) more separating replies toward leaf before eliminated/unique; total g+(z−1)+1+(b−g−1)=z+b−1. All adversarial replies truthful for a final surviving leaf (whose prior errors exhausted), so actual legal transcript. Other blocks or constant queries cannot separate these candidates. For b=1, z leaves exhausted and center initially also exhausted; formula z correct (equivalent no-lie star distinguishing). No assumption independent error budgets.

### Local first qualification on all-truth path
A cycle qualifies when all pair read counts r_u+r_v>=b+1=2t+2; before that some local alternative flipping two edges has ≤b mismatches. Every block must qualify before strategy can halt (product independence). Minimum qualifying cost a_i=(t+1)l (all counts t+1; if min s<t+1, others>=2t+2-s, total≥a). For bridge b+1 reads.
At a given cycle's very first qualifying query, intercept that answer. If qualifying counts all >=t+1, crossing edge j rose t→t+1 (other edges count≥t+1); at least z>=1 other edges have count exactly t+1 else already qualified. Inject opposite to original true word x* at j. Center x* cost1, leaves x* xor e_j xor e_k for the z minimal other edges each cost t+(t+1)=b (pre-crossing counts), current answer matches leaves. These are independent block worlds; all other block coordinates x*. Query j common, queries of the z other edges singleton, others irrelevant. Prefix cost≥(t+1)l+(l−1−z) because all other non-minimal edges at least t+2 reads. Residual lemma forces z+b−1 further queries, so local total≥(t+2)l+2t−1=p_i. If qualifying counts have minimum s≤t, every other ≥2t+2−s, sum≥s+(l−1)(2t+2−s)≥(t+2)l−2. General pair attack (prior b2 packet) forces b additional: before crossing some neighbor alternative cost exactly b, inject opposite, center1 and alt b; answer toward alternate on next b−1 separating calls, then need one more. Total≥(t+2)l+2t−1. Bridge same pair attack with a=b+1, p=2b+1; formula l_eff2 agrees. No truth assertion on altered response needed for counting qualification; read counts at interception are same as on original all-truth branch.
This is stronger than universal A+b pair lower for odd b with larger cycles because the last qualification may admit several simultaneously exhausted leaves.

### Compose and sort
Any correct interleaved adaptive strategy's all-truth path has an order pi of first block qualifications. Pick i maximizing bracket. Follow same true path before i first-qualifies, earlier blocks already cost ≥a_j. Inject local adversary as above, hold all other block worlds fixed (product independence), forces ≥p_i local reads. On terminal altered path any later block must have at least d_j total reads: unqueried bridge or two unqueried cycle edges can be flipped in that block alone, preserving answered bits and same ≤b mismatches. Total ≥A_b+k_i−sum_{j>i}s_j. Adversary may choose any i, so max. Min over all possible pi attained by sorting descending k_i: adjacent inversion k_x<k_y, suffix R, old maximum of affected brackets =max(k_x−s_y−R,k_y−R)=k_y−R, swapped both ≤k_y−R since savings nonnegative. Others unchanged. Combine previous largest independent block lower W+bM+b.
For b3 two triangles prior lower A+3=15, strengthened lower16 (direct exact16). For b3 triangle+square prior lower17, new18 (direct18). For G444 two squares lower21; G551 three triangles lower22. No numerical extrapolation.



## Independent proof audit, 2026-12-24 19:56 KST
Independently checked the fixed multiplicity minimum, single-cycle base, qualification and rank-lock lower, every constructive upper branch and basis compatibility. Single-cycle lower can be rederived from the onehot shell: answer every query false until n−1 indices have b+1 negatives. Just before the penultimate candidate would be eliminated, counts of n−2 excluded indices ≥b+1, its count b, final competitor t≤b. If t=b, next negative costs at least n(b+1)−1. Otherwise answer positive on that query; two candidates remain with residual allowances 0 and b−t−1, require ≥b−t further discriminating queries (answer as exhausted candidate), giving same bound. Set the actual even label via translation of odd baseline. Fixed schedule one coordinate b, others b+1 matches. Bridge is repeated bit. Largest-factor bound + free auxiliary rank and last qualifying pair injection justify p≥D+2B+1 and p≥3H+1. Rank-lock uses e=a,s≤D forced by late second-large injection, then alltruth qualification gap to exclude nonminimal crossing, then separate star exhausted-leaf adversary plus no-error rank forces s=rank(s), then standalone K−s via surjectivity of independent linear rows implies r=0. At that exact prefix the ONLY next possible query is independent auxiliary row; a dependent query or any large query consumes budget without reducing at least one of two separate residual bounds. Forced loop ends at rank D and gives contradiction. No summing incompatible attack paths. Star center residual b and z exhausted leaves exact z+b: repeatedly eliminate leaves by singleton no until last, favor leaf on common query, if common destroys center first all remaining leaves still need z'−1 reads; if last leaf singleton reached, count further separating reads until center excluded. Basis compatibility is reordering nonadaptive actual read instances, not caching. Upper all shared lies counted across both main blocks and aux; two initial odd flags force one each, valid onehot scan cannot hide one new substitution; odd d0,d1,d2,d3 candidate classification follows exact Hamming distances, even d1 baseline+flip pairs leaves, d≥2 all agreements correct. Early center e1 uses actual G2_even with aux sentinels first, one/two flags imply main even clean, zero flags basis rereads incl remaining main then ≤2 repair. Late center e1 uses G2≤p+1; both repeated-even clean invoke true inherited K−D continuation with all three lies remaining. Every cost fits. Checked G1/G2, deferred sentinel with residual1 only; no claim matching one sentinel validates basis under residual2. Recurrence and earlier scheduling lower K−1, fixed comparator, all finite generation formulas checked symbolically. Standard majority liar cycle parity prior Butler–Mao–Graham AAIM2007/Discrete Mathematics2010 DOI10.1016/j.disc.2009.05.011 (majority objective and unrestricted comparisons distinct); historical priority unconfirmed. Independent literal star DP 40 controls (12,370 states), 263,234 branch-budget parameter triples (dominance conditions), 624 exact BigInt generation identities. Additional actual native policy replay on NEW random even root worlds q=4,5,6,7, g=0..3 (7,320 runs), fresh legal 0..3 error schedules, every answer trace decoded and within cap; independent parity/discrepancy convolution over recorded per-edge counts checked exactly one compatible full product world, no exhaustive claim for large g. Maximum per q,g reached predicted K in every group. This is genuine recursively reusable mathematical proof and effective protocol, not causal AI improvement, physical experiment, arbitrary graph solution, b5 upper, or historical firstness. 

## Runnable native policy and heldout verifier
```python
import itertools,random
def solve(W,ls,errors,mutate=False):
 off=[0]
 for l in ls:off.append(off[-1]+l)
 trace=[]
 def q(k,j):
  i=off[k]+j;a=W[i]^int(len(trace)+1 in errors);trace.append((i,a));return a
 def L(k):return ls[k]
 base=[];y=[]
 # Basis-compatible fixed prefix across ALL factors: one actual read per basis bit.
 for k,l in enumerate(ls):
  v=[q(k,j) for j in range(l-1)]
  base.append(v[:]);y.append(v+[sum(v)%2])
 def shell(v):return [v[:j]+[1-v[j]]+v[j+1:] for j in range(len(v))]
 def pick(k,cand):
  while len(cand)>1:
   j=next(j for j in range(L(k)) if len({v[j] for v in cand})>1)
   a=q(k,j);cand=[v for v in cand if v[j]==a]
  assert len(cand)==1;return list(cand[0])
 def complete(ks):
  flags=[]
  for k in ks:
   y[k][-1]=q(k,L(k)-1)
   if sum(y[k])%2:flags.append(k)
  return flags
 def b2zero(ks):
  mismatch={}
  for k in ks:
   for j in range(L(k)-1):
    if q(k,j)!=y[k][j]:mismatch.setdefault(k,[]).append(j)
  if len(mismatch)==1:
   k,J=next(iter(mismatch.items()));assert len(J)<=2
   if len(J)==2:
    if q(k,J[0])!=y[k][J[0]]:
     for j in J:y[k][j]^=1
   else:
    j=J[0]
    if q(k,j)!=y[k][j] and q(k,j)!=y[k][j]:y[k][j]^=1;y[k][-1]^=1
 def restore(aux,b,even=()):
  if b==0:return
  flags=complete(aux)
  if flags:
   assert len(flags)<=b
   if len(flags)==b:
    for k in flags:y[k]=pick(k,shell(y[k]))
   else:
    assert b==2 and len(flags)==1;k=flags[0];v=y[k]
    obs=[(j,q(k,j)) for j in range(L(k)) for _ in range(1+(j!=0))]
    cand=[x for x in shell(v) if sum(x[j]!=a for j,a in obs)<=1];assert len(cand)==1;y[k]=cand[0]
  elif b==2:b2zero(list(aux)+list(even))
 def onehot_aux(k,v,aux):
  p=L(k);i=next((j for j in range(p) if q(k,j)!=v[j]),None)
  if i is None:y[k]=pick(k,shell(v));return
  h=next((h for h in aux if q(h,L(h)-1)!=y[h][-1]),None)
  if h is not None:
   y[k][i]^=1
   for j in range(L(h)-1):
    a=q(h,j)
    if a!=y[h][j]:y[h][j]^=1;y[h][-1]^=1;break
  else:
   if i==p-1 or q(k,i)!=v[i]:y[k][i]^=1
   else:y[k]=pick(k,[shell(v)[j] for j in range(i,p)])
 def odd(k,other,aux):
  p=L(k);v=y[k][:];z=[q(k,j) for j in range(p)];D=[j for j in range(p) if v[j]!=z[j]];d=len(D);assert d<=3
  if d==0:onehot_aux(k,v,aux)
  elif d==1:
   i=D[0];miss=0
   while miss<3:
    if q(k,i)!=v[i]:break
    miss+=1
   if miss==3:y[k]=pick(k,[x for j,x in enumerate(shell(v)) if j!=i])
   else:
    y[k][i]^=1
    if miss==0:restore(aux,2,[other])
    elif miss==1:restore(aux,1)
  elif d==2:
   i,j=D;a=[q(k,i),q(k,i)];e=2
   if a[0]!=a[1]:a.append(q(k,i));e=3
   bit=int(sum(a)*2>len(a));y[k][i if bit!=v[i] else j]^=1
   if e==2:restore(aux,1)
  else:y[k]=pick(k,[shell(v)[j] for j in D]+[z])
 def even_second(k,later,aux):
  v=y[k][:];p=L(k);z=[q(k,j) for j in range(p)];D=[j for j in range(p) if z[j]!=v[j]];d=len(D);assert d<=3
  if d==0:return False
  if d==1:
   i=D[0];miss=0
   while miss<3:
    if q(k,i)==v[i]:break
    miss+=1
   if miss==3:
    cand=[]
    for j in range(p):
     if j==i:continue
     x=v[:];x[i]^=1;x[j]^=1;cand.append(x)
    y[k]=pick(k,cand)
   elif miss==0:restore(aux,2,later)
   elif miss==1:restore(aux,1)
  else:
   cand=[]
   for a in itertools.product((0,1),repeat=d):
    x=v[:]
    for j,zj in zip(D,a):x[j]=zj
    if sum(x)%2==0:cand.append(x)
   if d==2:
    j=D[0];a=[q(k,j),q(k,j)];e=2
    if a[0]!=a[1]:a.append(q(k,j));e=3
    bit=int(sum(a)*2>len(a));cand=[x for x in cand if x[j]==bit];y[k]=pick(k,cand)
    if e==2:restore(aux,1)
   else:y[k]=pick(k,cand)
  return True
 def run(ks):
  if len(ks)==1:
   k=ks[0];l=L(k);obs=[(j,a) for j,a in enumerate(base[k])]
   for j in range(l):
    for _ in range(3):obs.append((j,q(k,j)))
   # first l-1 coordinates total4, last3; fixed exact
   cand=[x for x in itertools.product((0,1),repeat=l) if sum(x)%2==0 and sum(x[j]!=a for j,a in obs)<=3]
   assert len(cand)==1;y[k]=list(cand[0]);return
  k,h,*aux=ks;assert L(k)==L(h)
  flags=complete([k,h])
  if len(flags)==2:
   invalid=False
   for j in flags:
    v=y[j][:];z=[q(j,t) for t in range(L(j))];D=[t for t in range(L(j)) if v[t]!=z[t]]
    if len(D)==1:y[j]=z
    else:
     assert not invalid and len(D) in (0,2);invalid=True;cand=shell(v)
     if len(D)==2:cand=[cand[t] for t in D]
     y[j]=pick(j,cand)
   if not invalid:restore(aux,1)
  elif len(flags)==1:odd(flags[0],h if flags[0]==k else k,aux)
  else:
   if not even_second(k,[h],aux) and not even_second(h,[],aux):run(aux)
 run(list(range(len(ls))))
 return tuple(a for z in y for a in z),tuple(trace)
def params(q,g):
 ls=[q];D=q-1;K=4*q-1
 for _ in range(g):
  p=K-D-2;ls=[p,p]+ls;D+=2*(p-1);K=5*p+(D-2*(p-1))+2
 return ls,D,K
def lift(er,D,p):
 return frozenset((2*(p-1)+t if t<=D else 4*p+t) for t in er)

# Root new holdout; obtain true world by independent parity generation, verify transcript ambiguity by exact local parity candidate cost.
rng=random.Random(202612241954)
from collections import Counter
def independent_counts(ls, trace):
 c=0; costs=[]
 for l in ls:
  counts=[[0,0] for _ in range(l)]
  for i,a in trace:
   if c<=i<c+l:counts[i-c][a]+=1
  # Dynamic parity/discrepancy histogram, not enumeration of 2**l worlds.
  dp={(0,0):1}
  for a,b in counts:
   nd={}
   for (par,deg),num in dp.items():
    for x,z in [(0,b),(1,a)]:
     if deg+z<=3:nd[par^x,deg+z]=nd.get((par^x,deg+z),0)+num
   dp=nd
  costs.append([dp.get((0,e),0) for e in range(4)]);c+=l
 dp=[1,0,0,0]
 for group in costs:dp=[sum(dp[i]*group[j-i] for i in range(j+1)) for j in range(4)]
 return sum(dp)
nruns=0;hist=Counter();maxq={}
for q in [4,5,6,7]:
 for g,ns in [(0,200),(1,1200),(2,350),(3,80)]:
  ls,D,K=params(q,g)
  for j in range(ns):
   world=[]
   for l in ls:
    a=[rng.randrange(2) for _ in range(l-1)];world+=a+[sum(a)%2]
   errors=frozenset(rng.sample(range(1,K+1),j%4))
   w,tr=solve(tuple(world),ls,errors)
   assert w==tuple(world) and len(tr)<=K
   assert independent_counts(ls,tr)==1
   hist[(q,g)]+=1;maxq[q,g]=max(maxq.get((q,g),0),len(tr));nruns+=1
print('ROOT_HELDOUT',nruns,'MAX',maxq)
```
