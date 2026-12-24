# Root independent audit: exact full two-global-lie cactus recovery

2026-12-24 18:39 KST. For every nontrivial connected known simple cactus, binary labels modulo global complement, unit repeated existing-edge XOR queries, at most two adversarial substitutions shared globally, exact deterministic adaptive worst-case T2=max(2W+B+2,W+2M+2); fixed F2=3W+2B. W=|V|−1, B number of bridges/cycle blocks, M=max block freedom. Cactus one vertex requires zero separately; arbitrary graph and b≥3 not claimed. Prior Butler–Mao–Graham https://mathweb.ucsd.edu/~ronspubs/10_04_liar.pdf (cycle parity/syndrome and comparison liar game known; goal majority and different question menu). Prior finite Graph Atlas/NetworkX fixtures. Historical priority unconfirmed.

Root audit:
- Every possible valid edge-signature of a cactus is product of bridge bits and even parity vectors on disjoint simple cycle edges. Connectedness recovers labels modulo complement. For b=2 fixed Hamming ball separation: every bridge ≥5, each pair of cycle edge repetition counts ≥5; minimum 3l−1, yields F2.
- Universal all-truth qualification count per bridge3 and cycle2(l−1)+1=2l−1 (all two-edge alternatives require reads sum≥3; one count1 remaining2 optimal). Last first-qualification crossing: one local alternative exactly2 prior mismatches, differing on last query. Answer as alternative there; true world now discrepancy1, alternative discrepancy2; next separating reply as alternative retains true discrepancy2, cannot distinguish until one more separating query. Earlier qualified blocks already paid; yields A2+2=2W+B+2. Separate restrict largest block: odd-reference translated one-hot family of p=M+1 (bridge binary). Singleton equality liar lower n(b+1)−1 by all-negative until n−1 elimination threshold followed by last-two late-injection argument (before crossing counts b,r≤b, then b−r+1 separating queries). Thus local ≥3M+2; any other block needs ≥w even on altered adversarial path, since two unqueried cycle edges or unqueried bridge allows identical transcript alternate. Gives W+2M+2. These witnesses need not coincide.
- Balanced 2M≤W+1: phase1 all cycle bits once+bridges twice, each flag exactly1 error, two flags exhaust lies; one flag fixes all other blocks and single one-hot residue one-lie optimum 2w+1. No flags: all block baselines valid. Recheck all but one cycle bit and each bridge once. No mismatch implies baseline; across≥2 blocks initial hidden errors impossible, so baseline; exactly2 mismatches one cycle means two possible worlds with both lies spent, one check; exactly1 mismatch means baseline one lie or flip mismatch and omitted edge/bridge two earlier lies; up to2 checks. Total≤2W+B+2.
- Unbalanced 2M>W+1: unique maximal cycle p=M+1, U=W−M, M≥U+2. Read big all p and others only bases w_i, total W+1. Big even: finish others' sentinels to create same phase1, only smaller blocks can flag, w_i≤W/2, so same ≤2W+B+2. Big odd: one error spent, big correction one-hot, auxiliary baseline or exactly one alternate with its sentinel toggled, consuming remaining lie. Test big indices once stopping first positive; all no means residual lie spent, all auxiliaries baseline, ≤p−1 further truthful tests. First yes t creates sole no-extra-discrepancy big candidate i, all later candidates spent one. Test sentinels until mismatch. All match: no nonbaseline auxiliaries possible; one check of i then ≤p−t truthful tests, total t+(B−1)+1+(p−t)=p+B≤2p−1. Mismatch at ordinal k forces i exact and that block residual lie spent, ≤w_k truthful basis tests; t+k+w_k≤p+U+1≤2p−1. Thus odd≤W+2M+2. No cached observations; each repeat fresh; all error branches accounted. General lower and upper match.
- Distinct exact independent root JS policy implementation uses a different direct branch coding and fixes its own initial code bug: when completing a small cycle sentinel in EVEN-big branch, the stored baseline must contain the actual reported sentinel (not inferred even bit), flag then one-hot repair. The first validator found a small cycle lie and failed as it should; fixing the implementation, not the theorem, yielded all pass. Enumerates every valid product signature and error-time pair (includes duplicate schedules beyond termination, not distinct actual transcript count). Exact source structures graph atlas G334 and NetworkX 5+8 as author; plus independent pairs [4,4] and balanced controls. Root result:
[3,1]: 528 schedules, cap=actual worst10
[5,1,1]:10944 schedules, cap=worst17
[8,5]:831488 schedules, cap=worst27
[4,4]:9792 schedules, cap=worst16
[3,3,3]:10944 schedules, cap=worst17
Total 863696 schedule checks, all signatures exact. Author actual distinct trajectories 526,336 for 5+8, 6,656 G334, independent G334 direct optimum17. Not hardware, no speed claim, no independent AI causal effect.
```javascript
function rootCactusAudit(){
function onePolicy(sizes,truth,err1,err2){
const W=sizes.reduce((s,k)=>s+(k===1?1:k-1),0),B=sizes.length,M=Math.max(...sizes.map(k=>k===1?1:k-1)),cap=Math.max(2*W+B+2,W+2*M+2);
let calls=0;const read=(i,j)=>{const k=calls++;if(calls>cap)throw Error("cap");return truth[i][j]^(k===err1||k===err2?1:0)};
const parity=a=>a.reduce((x,y)=>x^y,0);const base=[],sent=[],flags=[];
const complete=(i)=>{let v=read(i,sizes[i]-1);if(v!==base[i][sizes[i]-1])flags.push(i);if(sizes[i]>1)base[i][sizes[i]-1]=v;return v};
const fix=(i,j)=>{base[i][j]^=1;if(sizes[i]>1)base[i][sizes[i]-1]^=1};
function truthfulFind(i,choices,orig){if(choices.length===0)throw Error("no choice");for(let a=0;a<choices.length-1;a++){let k=choices[a];if(read(i,k)!==orig[k])return k}return choices.at(-1)}
function onehot(i,remaining,initial){let inds=[...Array(sizes[i]===1?2:sizes[i]).keys()];if(sizes[i]===1){const ans=[read(i,0),read(i,0),read(i,0)];base[i][0]=ans.reduce((a,b)=>a+b,0)>=2?1:0;return}
if(remaining===0){base[i][truthfulFind(i,inds,initial)]^=1;return}
const discrepancies=inds.map(()=>0);
for(const t of inds)for(let rep=0;rep<(t===0?1:2);rep++){const v=read(i,t)^initial[t];for(const c of inds)discrepancies[c]+=(v!==+(c===t))?1:0}
const candidates=inds.filter(j=>discrepancies[j]<=1);if(candidates.length!==1)throw Error("onehot");base[i][candidates[0]]^=1;
}
function phase1All(skip){for(let i=0;i<B;i++){if(i===skip)continue;let k=sizes[i];if(k===1){let a=read(i,0),b=read(i,0);base[i]=[a];if(a!==b)flags.push(i)}else{base[i]=Array.from({length:k},(_,j)=>read(i,j));if(parity(base[i]))flags.push(i)}}}
function phase2(){
if(flags.length===2){for(const i of flags){if(sizes[i]===1)base[i][0]=read(i,0);else onehot(i,0,base[i].slice())}return}
if(flags.length===1){const i=flags[0];onehot(i,1,base[i].slice());return}
let bad=[];for(let i=0;i<B;i++)for(let j=0;j<(sizes[i]===1?1:sizes[i]-1);j++)if(read(i,j)!==base[i][j])bad.push([i,j]);
if(bad.length===0||new Set(bad.map(x=>x[0])).size>=2)return;
if(bad.length===2){const [i,j]=bad[0];if(read(i,j)!==base[i][j]){base[i][j]^=1;base[i][bad[1][1]]^=1}return}
if(bad.length===1){const [i,j]=bad[0];if(read(i,j)===base[i][j])return;if(read(i,j)!==base[i][j])fix(i,j);return}throw Error("invalid");
}
if(2*M<=W+1){phase1All(-1);phase2()}
else{
const i=sizes.findIndex(k=>k===M+1),p=sizes[i],other=[...Array(B).keys()].filter(k=>k!==i).sort((a,b)=>sizes[b]-sizes[a]);base[i]=Array.from({length:p},(_,j)=>read(i,j));const orig=base[i].slice();for(const z of other){let n=sizes[z];base[z]=Array.from({length:n===1?1:n-1},(_,j)=>read(z,j));if(n>1)base[z].push(parity(base[z]))}
if(!parity(orig)){for(const z of other)complete(z);phase2()}
else{let t=-1;for(let j=0;j<p;j++)if(read(i,j)!==orig[j]){t=j;break}
if(t<0){base[i][truthfulFind(i,[...Array(p).keys()],orig)]^=1}
else{let dev=-1;for(const z of other)if(read(z,sizes[z]-1)!==base[z][sizes[z]-1]){dev=z;break}
if(dev>=0){base[i][t]^=1;let z=dev,lim=sizes[z]===1?1:sizes[z]-1;for(let j=0;j<lim;j++)if(read(z,j)!==base[z][j]){fix(z,j);break}}
else if(t===p-1||read(i,t)!==orig[t])base[i][t]^=1;
else base[i][truthfulFind(i,[t,...Array.from({length:p-t-1},(_,j)=>t+j+1)],orig)]^=1;
}}}
if(JSON.stringify(base)!==JSON.stringify(truth))throw Error("decode "+JSON.stringify({sizes,truth,err1,err2,base,calls}));return calls}
const results=[];for(const sizes of [[3,1],[5,1,1],[8,5],[4,4],[3,3,3]]){let W=sizes.reduce((s,k)=>s+(k===1?1:k-1),0),B=sizes.length,M=Math.max(...sizes.map(k=>k===1?1:k-1)),cap=Math.max(2*W+B+2,W+2*M+2),checks=0,worst=0;for(let word=0;word<(1<<W);word++){let pos=0,truth=sizes.map(n=>{let bits=Array.from({length:n===1?1:n-1},()=>word>>pos++&1);if(n>1)bits.push(bits.reduce((x,y)=>x^y,0));return bits});for(let a=-1;a<cap;a++)for(let b=a+1;b<=cap;b++){worst=Math.max(worst,onePolicy(sizes,truth,a,b));checks++}}results.push({sizes,W,B,M,cap,worst,checks})}return results}

console.log(rootCactusAudit());
```
## Author full proof (independently audited above)
# Complete two-global-lie cactus theorem: dominant block and deferred sentinel
2026-12-24. Closes prior balanced theorem and unbalanced source interval; independently audited above. Prior packets proof-evolution-cactus-lies.md, proof-evolution-two-lie-cactus.md, proof-evolution-exclusive-lies.md. Distinct new proof primitive is deferred sentinel after first positive correction answer, not simply another direct run. No hardware or participant trial.

## Exact result
Known connected simple cactus, unknown fixed binary vertex labels modulo complement, each repeated query existing edge XOR, unit price, at most TWO substitutions total. Block independence as prior. Let w_i=1 bridge and l_i−1 cycle, W=sum w=|V|−1, B=#blocks, M=max w. For nontrivial cactus, exact adaptive worst-case
     T_2 = max(2W+B+2, W+2M+2).
Exact fixed from prior all-b:
     F_2=3W+2B.
Tie iff B=1 (one bridge or one cycle); strict if B>=2 since F_2−(2W+B+2)=W+B−2>0 and F_2−(W+2M+2)=2(W−M+B−1)>0. Single vertex/no queries optimum0 separately. All b>=0 fixed and prior all-b lower unchanged, no b>=3 adaptive claim.

Balanced prior 2M<=W+1 => exact 2W+B+2; largest-block lower W+2M+2<=2W+B+2 (since B>=1), done. New proof handles ALL unbalanced 2M>W+1. This implies U=W−M (#other basis reads), M>U+1, hence M>=U+2; maximal block is necessarily a cycle of length p=M+1>=3 (bridge w1 cannot satisfy inequality). Unique dominant block. Sort other blocks descending w (unnecessary for bound in unbalanced case but convenient). Number other blocks B−1<=U.

## Universal lower (already rigorously proved in prior packet, repeated briefly for connection)
A_b=W ceil((b+1)/2)+B floor((b+1)/2), T_b>=A_b+b by last-first-qualification pair attack: along all-truth path every block must eliminate local alternatives with <=b discrepancies; min local read count a_b as earlier. At last first-qualification query, some alternate differed in query and had exactly b prior mismatches. Inject opposite then answer as alternate on next b−1 separating calls, both survive until one more separating call. All blocks had qualification count at crossing, add b. For b=2 gives 2W+B+2. Second lower choose largest block, hold others fixed; single-block optimum (translated onehot shell for cycle; repetition for bridge) is 3M+2, and other blocks need at least their noiseless dimensions even along that local adversarial path (unqueried bridge or two unqueried cycle edges would allow another product world with same transcript). Gives ≥3M+2+U=W+2M+2. Different paths allowed worst-case. Combined max.

## New upper: read dominant cycle FULL, others only NOISELESS BASES
Read each p edge of dominant cycle once, each other cycle all but one edge once, each bridge once. Initial cost p+U=W+1. For each other block infer baseline completion: cycle omitted bit chosen for even parity, bridge baseline is observed bit. Define its SENTINEL query as omitted edge for cycle and repeated bridge for bridge. Given no further than one lie across these basis reads, possible worlds in any other block are baseline, or flip exactly one basis bit and additionally omitted bit for cycle (bridge flip only); latter are exactly w_i alternatives, each differs from baseline at sentinel. Thus sentinel is a group-level test whose deviation is shared by all alternatives; if knowing lie exhausted, at most w_i truthful basis queries locate which alternative or baseline. Fresh rereads throughout, no caching substitution.

### Case D: dominant cycle initial parity ODD
Exactly one lie already in dominant initial reads. Let v be reported odd p-bit vector. Actual big block is v xor e_j for exactly one j, initially unknown. Querying big edge j and comparing to v_j is singleton test for correction index. Big candidate prior discrepancy wrt initial dominant phase exactly1. One global lie remains, which may have occurred in initial basis of other blocks or may occur during future calls. Crucial state: at most ONE other block differs from baseline, such a difference already consumes the remaining lie. Thus correction singleton subgame is coupled to a family of group sentinels; cannot simply solve each independently.

1. Query each big correction singleton ONCE in any fixed order, until first positive (different from v). If all p answers negative, one must be a lie at true correction index. Both global lies now spent in dominant block, all other blocks equal baseline. There are p big correction candidates with exactly one new discrepancy each; identify by at most p−1 truthful singleton tests. Extra cost after initial phase <=2p−1.

2. First positive at position t (candidate i). Big worlds:
 - true index i has zero added discrepancies in this repair prefix;
 - each index not yet tested (p−t of them) has one added discrepancy (false positive at i);
 - any previously tested index would need two added discrepancies (its false negative plus i false positive), impossible.
 Thus i is sole zero-added-error big candidate. All nonbaseline other-block worlds must pair with i, since they already consumed residual lie.
 Now query other block sentinels, fresh, until first differs from baseline, or all match.

2a. All sentinels equal baseline: no other block could be a nonbaseline alternative, since it already spent residual lie and sentinel would truthful differ. All others clean. Big i has no additional discrepancy, other p−t candidates have spent residual lie. If none, i fixed. Else query singleton i once: yes identifies i (others would require second new discrepancy); no places i also at one added discrepancy, while others unchanged. Then all p−t+1 feasible big candidates have exhausted global budget, so at most p−t truthful singleton tests suffice. Total extra ≤t+(B−1)+1+(p−t)=p+B. Since B−1<=U and M>U+1, B<=U+1<M=p−1, certainly p+B<=2p−1. (If no other candidates or no other blocks, cheaper.) This is a genuine adaptive advantage relative to completing all sentinels first; doing so before correction can cost extra1 or more in unbalanced regime.

2b. First sentinel deviation occurs in other block R at ordinal k (1..B−1). Remaining lie now certainly spent: either R basis had one lie (R nonbaseline alternative, sentinel truthful) or R basis correct and sentinel was false. All other blocks baseline because their nonbaseline would spend an extra lie in addition to this deviation; all previously tested sentinels confirmed. Big i necessarily true (all other big candidates already spent remaining lie, incompatible with this deviation). Distinguish baseline or one of w_R alternatives of block R by at most w_R truthful basis rechecks, infer missing bit from parity or actual bridge. No need remaining sentinels. Total extra ≤t+k+w_R ≤p+(U+1)≤p+M=2p−1, since U≥w_R+(k−1) from at least k−1 other positive-integer basis sizes and M>U+1. All labels now recovered.

Thus odd dominant branch always costs at most (W+1)+(2p−1)=W+2M+2. This is the second lower term. Important exact guard: only under at most TWO total lies does odd dominant leave one, making at most one nonbaseline auxiliary block and all positive sentinel branches budget-exhausted. A second odd block is not independently allowed a fresh lie. Big repair queries are singleton tests, not arbitrary queries.

### Case E: dominant cycle initial parity EVEN
Complete every other sentinel, regardless of answers, producing full phase1 of previous b2 protocol: all cycles scanned once and bridges twice. Cost W+B. Big is unflagged. If two other flags, each initial one lie and repair each noiseless with <=w_i extra, total <=2W+B. If one other flag j, unique initial lie there, all other initial blocks clean (even big cannot hide 2 additional lies). One-hot correction with remaining1 costs 2w_j+1; total W+B+2w_j+1<=2W+B+2 because M>=w_j and W≥M+w_j≥2w_j. If no flags, use previous phase2 verification (again read all but one edge of each cycle and each bridge once, cost W): no mismatch means baseline true; mismatch in >=2 blocks means phase1 clean; one block two mismatch positions => two possibilities both spent, one more test; one mismatch => baseline has one discrepancy, alternate two; at most two more tests. Thus cost<=2W+B+2. Full proof of those cases in prior packet, repeated here with same original block assignments, not assuming extra budget.
Combined both cases upper max equals lower. Balanced plus unbalanced covers all graphs in declared family. No brute force needed. No sorting dependency beyond positive sizes; choosing largest simplifies unbalanced. Even if unbalanced case largest lower term does not dominate, our protocol still meets max exactly, e.g. G334.

## Transferrable new interface: deferred sentinel correction
A dominant repair factor reduces to exclusive onehot size p with an exact shared residual budget one. Auxiliary factors are baseline plus w_i alternatives, each alternative spends residual lie in its basis transcript and makes one future binary sentinel deviate. First test every dominant candidate at most once, stopping first positive:
- all negatives certifies residual lie in main factor and auxiliaries baseline;
- first positive creates one zero-error candidate and remaining candidates budget-exhausted. At this point querying auxiliary sentinels is profitable because any deviation forces dominant zero-error candidate and localizes spent error. If none deviates, repair remaining exclusive candidates via one check of zero-error candidate and noiseless search.
Exact upper 2p−1 AFTER the initial profile for p−1≥B (all-match branch p+B) and p−1≥max_k(k+w_k) (deviation branch). In cactus unbalanced these follow M>U+1. This abstract compatibility criterion can transfer to other typed certificates whose auxiliary alternative states share a sentinel and are individually resolvable in w_i noiseless queries. It is a new policy using evidence from two blocks, not independent local optimality. Does not hold if auxiliary alternative may remain sentinel-equal or lie budget not shared, if residual >1, or if a dominant positive can admit multiple zero-error corrections. E.g. with residual2 an auxiliary alternative and a false positive in main could coexist; inference of unique big world after sentinel deviation fails. If cached/repeated identical physical reading treated as fresh, substitution counting breaks. No independent-block overlap (diamond previous negative).

## Actual source and exact native verification
Use prior pinned NetworkX 3.5 raw test_cycles.py blob1b43929aae00be120f7fb2cd2780cd7d4ad20b03. Native urllib fetch https://raw.githubusercontent.com/networkx/networkx/networkx-3.5/networkx/algorithms/tests/test_cycles.py ; verify git blob, source substring test_chordless_cycles_graph first undirected graph add_cycle range(5), add_cycle range(4,12), sharing vertex4, before later chord. Two cycle sizes 5,8; W11 B2 M7; formula max26,27=27, fixed37. Earlier exact interval27..28 now CLOSED. Raw fixture only, not real sensor observations.
Distinct new public Graph Atlas native gzip exact 8887B SHA256 73fc416df0164923607751cb759f4ae81deb5f6550bf25be59c86de3b747e41d blob b0a987018f8c984ec88e37d0af4e4b974b1049d8; selector predeclared first connected cactus ≥3 blocks with 2M>W+1 (atlas ordered indices). Independent cycle DFS verification, no package install. G334 V7 E7 edges [(0,1),(0,2),(0,4),(0,5),(2,3),(3,6),(5,6)], single cycle (0,2,3,6,5) plus bridges 0-1,0-4. Weights 4,1,1; W6 B3 M4, unbalanced 8>7, max17,16 -> adaptive17, fixed24. Novel multi-sentinel test, not just retest old atlas graphs.
Native Python exhaustive all root-fixed label worlds and all two-error-position sets within proven cap, dedup actual query-answer transcripts (positions beyond termination can duplicate). Assert exact true edge signature and cap at every schedule; verify fixed certificate repeated edge multiplicities all root-fixed nonzero label differences have minimum Hamming weight5. Exit0. Actual output:
SOURCE 8887 73fc416df0164923607751cb759f4ae81deb5f6550bf25be59c86de3b747e41d b0a987018f8c984ec88e37d0af4e4b974b1049d8
UNBALANCED_ATLAS 334 7 7 [(0, 1), (0, 2), (0, 4), (0, 5), (2, 3), (3, 6), (5, 6)] [[(0, 2), (2, 3), (3, 6), (5, 6), (0, 5)], [(0, 1)], [(0, 4)]]
REPLAY atlas334 weights [4, 1, 1] worlds 64 schedules 154 leaves 6656 adaptive 17 fixed 24 min_dist 5
REPLAY networkx_initial_cycle5_8 weights [7, 4] worlds 2048 schedules 379 leaves 526336 adaptive 27 fixed 37 min_dist 5
Strong direct independent prior capped-count Bellman with parity automorphism, no theorem pruning, b2 on atlas334 17/17,456 states PASS. Previous 5+8 direct cap250001 at T22 trial remains INCOMPLETE, not optimum proof; new lower hand proof and exhaustive native strategy replay now exact 27. No expensive full direct re-search required. All previous balanced source direct controls preserved. The independent replay code above implements the complete policy. No empirical runtime gain claim, one query cost abstract. Prior art Butler/Mao/Graham 2007 majority paper's parity trick credited as in prior; this new all-cactus b2 exact and deferred sentinel interface not found in prior searches, priority unconfirmed. Not general arbitrary graph / b3.
