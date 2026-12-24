# A corrected answer to Hocquard's Open Question 12: triangular cylinders and proof transport

Independent root audit, 2026-12-24. Primary: https://arxiv.org/html/2612.32412v2, section 7, Remark 7.13, Proposition 7.14, and Open Question 12. The printed question supposes the volume lower bound fails at every odd circumference for heights 3 and 5. Under the exact printed coordinates and total acquisition rule, this is false at Cyl(3,3) and Cyl(5,5). New corrected classification: at height 3 the exact acquisition number is m for all m≥2 (both parities); for odd m≥3 the volume lower bound is attained only at m=3. At height 5, acquisition number ≥ceil(15m/11) for every m≥2; at odd m≥3 the volume bound is attained only at m=5. Exact height-5 acquisition generally remains open; at m=11 even the sharp row relaxation ceiling 15 is impossible by exact tight-cover enumeration. The proof is computer-verifiable finite profile enumeration plus analytic infinite argument, not a claim of a wholly hand-only proof. Historical priority beyond the pinned paper unconfirmed.

## Independent audit and actual proof generator
- Read source's actual coordinate definition at section 7 and sharp cylinder b boundaries, original acquisition rule, degree3 max stack8, capacity Lemma5.8 and author distinction between computer-certified and hand results. No source text substituted for proof. Other literature search no closer result verified.
- Reimplemented exact connected footprint generation and induced last-merge dynamic programming in Python, independent from author's JS recursive generation. Counts 1,3,9,28,90,282,875,2700 connected rooted plane sets; 1,3,3,13,6,15,12,48 constructible; 29,900 DP states and 343,451 hits, 2,2,4,7,6,10,10,13 distinct row profiles. Checked orientation count ≤4 and max profile height4. Therefore all actual cylinder fusion trees lift to plane along their spanning merge tree even if extra wrap adjacency exists; distinct vertices imply injective lift. Analytic endpoint/parity argument extends inequality from h=3,5 to all odd h≥3. Independently checked exact shifted profiles through h=23 and sharp h5 additive second dual.
- Independently constructed legal move sequences for all five prototypes from subset-last-merge DP (not reusing authored sequences), replayed 159 fresh explicit boards m=2..160, 64,395 legal moves and exact m final stacks. Independent literal periodic graph replays the two exception witnesses 15 and 43 legal moves respectively. Checked actual 484 tight placements and exact all-branch 1,543-state UNSAT at m11 height5, independent exact primal cover weights and dual cap22; no claim arbitrary h5 optimum.
- Actual proof-transport extraction from two independently verified small tilings: exhaustive 216 insertion cut triples yields exactly [2,1,1]; only new tiles masks983280 and16106127360. Coordinate proof shows extension to all odd m, not interpolation. Author heldout m7→9 repeats the same cut; wrong cut disconnects an actual tile into 4,2,2 cells, fail closed. Strong direct exact-cover and row LP tie at their respective finite/projected goals; no running-time or model causal superiority.
- This is an actual cross-domain use of typed certificate construction developed from previous exact cactus proofs. It is evidence that explicit proof interfaces can be combined and generate a new mathematical theorem, not independent evidence that Neuron increases AI performance. Strict causal experiment remains deferred.

## Detailed original proof (audited above)
# P08-GEN 01: proof-generating interface, triangular cylinder exact theorem and sharp projection boundary
Original proof dated 2026-12-24; independent audit above. Distinct from cactus liar game, no participant/causal experiment. Source Hocquard arXiv:2612.32412v2 https://arxiv.org/html/2612.32412v2, Remark7.13, Proposition7.14, Open Question12. The author explicitly states odd-circumference cylinders heights3,4,5 fail volume lower bound and asks hand explanation for 3 and5; this literal blanket statement has small positive counterexamples below. No assumption about unstated author's intended range. Primary model uses unit triangles a,b,t, U(a,b,0) adjacent D(a,b,1),D(a−1,b,1),D(a,b−1,1); a modulo m, 0<=b<h, no wrap b. One token each, legal move entire nonempty stack onto neighboring nonempty stack at least as heavy. Min number final stacks a_t. Source maximum size8 in degree3, constructible footprint equivalence (Theorem2.7), 19 free polyiamonds (Theorem5.3), and capacity max4 of either orientation (Lemma5.8). We independently generate full profile table below, not relying on source computational outputs.

## Part 1: P08-GEN typed extraction from independently verified donor, before target calculation
Prior exact recursive three-lie cactus theorem: https://github.com/song0328/research-evidence/blob/c9505ed77eff87945f68834b2eaed15c6bb1f6d0/checks/recursive-exact-three-lie-cactus-engine.md. Prior donor input signature (D,B,H,K,b=3, independent binary-linear query menu, fixed basis-prefix replay, exact lower, executable upper, no cross-factor queries/shared budget). Transform p=K−D−2, append two p-cycles, D'=D+2p−2, K'=5p+D+2. Lower crossing lock forces previous qualification minimal, rank-independent aux prefix, equality of two restricted continuation bounds; if cap is one smaller, no legal next action. Upper consumes inherited exact continuation precisely on matched clean cycle branch; both large sentinels after reordering all bases maintain interface. Output signature allows same transformation again. q3 actual 11→39→131→415→1275; independent root verified. At the time of original construction, five-lie and general odd matched-copy modules were not used as verified donors. Odd interface: sufficient/necessary pair count gate for exhausted-tier terminal, one missing old coordinate legal-lie counterexample; no full general b7 result.

Typed general extraction rule:
- Input exact certificate pair (L,U): universally valid lower obligation with explicit slack/residual resource; executable achieving U plus fixed boundary/precondition signature, verified raw input. Do not treat just scalar optimum as reusable.
- Extract tight face/interface: if target bound attained, every nonnegative local slack equals0 (or equality constraints in a global lower argument); record permissible internal states and precise external compatibility. A missing guard yields a counterexample, not a weaker equivalent proof.
- Find parameter-changing constructor (insert a certified patch, append blocks, etc.) and matched lower recurrence. Solve local interface equalities independently of global enumeration. Constructor must preserve resource/feasibility and lower value change; require verifier of new raw instance. If lower cannot transfer, output scope-limited upper; if upper fails at tight face, output lower and exact missing obligation.
- Return updated exact certificate pair and same type signature only if both close; otherwise no new recursive claim. Generic schema is ordinary certificate composition; value here is concrete automatic extraction of a new useful interface/patch and new exact theorem in unrelated domain, not asserted universal new mathematical theorem.

Prior AI context (primary source checked): LEGO-Prover Wang et al arXiv:2310.00656v3 grows verified reusable lemma library, generates >20k skills; REFACTOR Zhou et al arXiv:2402.17032v1 extracts reusable theorems from existing Metamath proofs, shortens library proofs. Berlot-Attwell et al arXiv:2504.03048v1 reports no evidence direct/soft LEGO lemma reuse and equal-compute performance gain disappears. P08-GEN does NOT test model learning, causal benefit, or beat equal-compute baseline: same-data exact solver and row LP are strong direct controls, tie where they should. New object is auditable constructor/certificate pair, not an empirical AI claim.

## Part 2: autonomous finite profile extraction (local complete lower interface)
A legal constructible footprint rooted at a final target is obtainable recursively: singleton, or disjoint union of constructible root-stack X of size s and constructible neighbor-root Y of size k<=s, merge Y→X. Restrict total size<=8. Completeness by last merge: every nontrivial actual fusion history partitions into its two pre-last disjoint root stacks; reverse recursively. Sound by form both independently on disjoint vertices then merge. The generator stores each translated footprint with root at (0,0,t); for each s=1..7, each neighbor r, each k<=s with s+k<=8, union disjoint stored X and translated Y. Number of root-normalized sets per orientation t=0 or1 at s1..8: 1,3,3,13,6,15,12,48. Project to row profiles, delete horizontal coordinates and root, retain consecutive row pair (u_b,d_b), normalize lowest row0. Counts by size 2,2,4,7,6,10,10,13. All source max capacity up/down<=4 checked.

Independent method: enumerate every connected size<=8 set containing origin in infinite plane by growing one adjacent cell (counts 1,3,9,28,90,282,875,2700), use subset last-merge DP on actual induced geometry to determine if constructible at origin (54,127 memo states), recover exactly same rooted counts and exact row profiles (zero mismatch). Other orientation by reflection (a,b,t)→(−a,−b,1−t). This is independent of bottom-up rooted merge generation and does not rely on source 19 shapes. A real cylinder fusion TREE lifts to plane by unique paths from root, with no duplicate lifted cells since actual cylinder vertices distinct. Thus every actual cylinder footprint row profile is in plane catalogue, even m=3 or5 (additional wrap-edge adjacencies do not invalidate lifting along chosen tree). Conversely any generated plane footprint may fold only if injective; when injective its moves still legal. Used only needed implications, not assuming all projected combinations realizable.

## Part 3: general odd-height quantitative lower
For h odd>=3, row index b=0..h−1, define tile weight
 W_h(P)=sum_b [(-1)^b(u_b+d_b)+(2b−h+1)(d_b−u_b)].
Board has u_b=d_b=m each row, total 2m (h odd). All footprints size s satisfy W_h(P)<=(h−2)(8−s). Exact certificate: enumerate row profiles and all allowable shifts for h3,h5. Max by size:
 s: 1 2 3 4 5 6 7 8
 h3: 3 2 5 4 3 2 1 0 (6,5,10,14,10,15,12,13 shifted profiles)
 h5: 5 2 7 8 5 2 3 0 (10,9,18,28,22,35,32,39 shifted profiles).
These maxima ≤(h−2)(8−s). General h≥5: every profile width in row direction at most4. For fixed profile of ℓ rows, shift k, I=sum(d−u), A=sum(-1)^r(u+d), J=2 sum r(d−u); W_h(k)=(-1)^k A+J+(2k−h+1)I. Within each shift parity, maximum at one endpoint (k smallest if I<0, largest if I>0; any if I=0). Both parities available at h>=5. Increasing h by2 keeps endpoint parity, increases each maximum by 2|I| (or0). Capacity ≤4 of each orientation gives |I|≤8−s, so increment≤2(8−s), completing induction for every odd h. This is finite exact arithmetic certificate, not claiming pure hand proof without profile table, though table check small and reproducible.
For k stacks, δ=sum(8−s)=8k−2mh. Sum gives 2m≤(h−2)δ, thus
 a_t(Cyl(m,h)) >= ceil(mh/4 + m/[4(h−2)]).
For h=3, exactly lower m, all m>=2 including even. For h5, first bound ceil(4m/3). New linear excess over volume for all fixed odd h.

## Part 4: exact h3 all circumference by auto-extracted repeatable patch
Oblique rhombus R(a,b) means both U,D cells at (a,b), reduce a modulo m. Define five plane constructible prototypes by rhombus coordinates:
 E={(0,0),(1,0),(−1,1),(0,1)} (8)
 F={(0,0),(1,0)} (4)
 C={(1,0),(0,1),(1,1)} (6)
 G={(1,0),(0,1),(1,1),(0,2)} (8)
 L={(0,0),(1,0),(0,1)} (6).
A prototype's translated legal move list checked independently by actual edge adjacency and stack weights. Compact explicit move sequences (a,b,t) triples; all root moves verified; see code literal prototypes:
 E: 000→001,101→100,100→001,011→010,(-1,1,0)→(-1,1,1),(-1,1,1)→010,010→001.
 F: first three E moves.
 C: 111→110,100→101,101→110,010→011,011→110.
 G: 010→011,021→020,020→011,111→110,100→101,101→110,110→011.
 L: first three E moves,011→010,010→001.
Triple strings 000 mean (0,0,0), etc; negative explicit. Plane prototypes have size<=8 and fold injectively as used for m>=2.

Even m=2k: for each i=0..k−1 place L+(2i,0), C+(2i,1). Exactly covers two adjacent columns, three rows by two 6-stacks; k blocks, m total.

Odd m=2k+1 (k>=1): for i=0..k−2 place E+(2i,0), F+(2i−1,2), with a mod m, then C+(m−3,1), F+(m−2,0), G+(m−4,0). Count 2(k−1)+3=m. Row0 E covers [0,m−4] (empty if m3), closing G at m−3 and F at m−2,m−1. Row1 E covers a=m−1 and [0,m−5] if k>=2 (empty if k1); closing C at m−2, G at m−4,m−3; for m3 G covers m−4=-1≡m−1 and m−3=0, C at1. Row2 repeated F covers same a as E row1, closing C at m−3,m−2 and G at m−4. These disjoint full rows. For m3, no repeats, C/F/G cover all; all folds injective. Thus a_t(Cyl(m,3))=m for EVERY m>=2. This exact theorem stronger than source volume statement. Volume lower bound ceil(3m/4) attained at odd m=3, not odd m>=5. It gives newly generated full infinite family, not sample extrapolation.

Automatic patch extraction evidence (actual run, not just hand pattern): obtain independent exact covers at m5 and m7 using direct complete footprint placements/branching on rare uncovered cell. m5 masks 789519,808452096,251854848,960,12644400; m7 masks 201375759,3299340189696,1030842482688,15360,983280,16106127360,51555336960. Enumerate all 216 row-specific width2 insertion cuts (c0,c1,c2), map each old cell a→a+2*[a>=c_b], exact image set of each old tile must occur in actual m7 tiling. UNIQUE accepted cut [2,1,1]; remaining two new tiles exactly E+(2,0), F+(1,2). Held-out m7→9 independently found same cut and patch with three other equivalent positions. The repeated patch is then proved by explicit coordinate algebra above (finite extraction alone not universal proof). Negative cut change one coordinate [2,2,1] maps original old tile mask12644400 to mask51552387840, disconnected into 3 components of sizes4,2,2; no legal fusion can connect, so naïve seam composition invalid. This is a concrete typed interface discovered from exact certificate pair; no claim direct solver cannot itself discover it. Direct actual replay of explicit all-m constructor from m2..100: 99 boards,25,245 legal physical moves, exact partitions, final m stacks. Root can independently replay plane prototype sequence and algebra.

## Part 5: h5 exact volume-attainment classification and generated second dual
Initial h5 bound W≤3δ, equality forces a tight face of 20 shifted row profiles (six size7, fourteen size8). Explicit integer vector V=[5,0,1,−6,1,1,−6,1,0,5] (row order u0,d0,u1,d1,...), found by finite symmetric search against those tight profiles, V(P)≤0 on every tight piece while board V=2m. On all other profiles, exact check 4V(P)≤11[3(8−s)−W(P)], worst ratio V/slack=11/4. Summing this lower yields 2m≤(11/4)(3δ−2m), δ≥10m/11. Equivalently simple final dual weight vector scale22 [9,0,4,−2,4,4,−2,4,0,9] gives each tile ≤22 (max by size1..8:9,9,18,22,22,22,22,22), board total30m. Therefore
 a_t(Cyl(m,5)) >= ceil(15m/11) for every m>=2.
This is actual NEW lower formula; proof generated by tight-face refinement of initial certificate, not merely adding another finite solve. Exact row LP optimum ties: symmetrize by reflection reversing row+swap orientations. Combined paired coordinates v=(a0+a9,...,a4+a5). Five actual projected profiles v=[2,1,1,0,0],[2,2,1,0,0],[2,1,2,2,0],[0,1,2,1,4],[2,2,1,2,1] weighted respectively 1,1,3,4,6 over11 yield each paired row exactly2, total tile mass15/11. Split each coefficient evenly between actual profile and its reflection. Representative full profiles respectively [0,0,0,0,0,0,0,1,1,2] size4; [0,0,0,0,0,0,0,1,2,2] size5; [2,1,2,2,0,0,0,0,0,0] size7; [0,1,2,1,2,2,0,0,0,0] size8; [0,0,0,0,0,1,2,1,2,2] size8. Thus no row-only linear weighting improves slope15/11. Strong direct LP matches same information (no superiority claim).

For odd m>=9, 15m/11−5m/4=5m/44>1, hence strict over volume bound. m3 lower5 vs volume4; m7 lower10 vs volume9. m5 lower7 equals volume7 and exact cover achieved below. Thus for h5 odd circumference m>=3, volume bound attained iff m5. Combined h3, the literal blanket failure in Remark7.13 false at precisely (3,3),(5,5) in these heights/odd m. This resolves a corrected exact classification of the published Open Question12 rather than proving false statement.

Counterexamples direct literal independent replay: m3,h3 masks [199875,828,61440] size8,6,4 and final roots3:6,6:8,13:4. m5,h5 masks [789519,66496,12644400,52059832320,32993938767872,528247154540544,564606740201472], size8,5,8,8,5,8,8, final roots1:8,7:5,13:8,25:8,30:8,37:8,42:5. Index i=2*(bm+a)+t. Independent actual graph subset-last-merge verifier constructed/replayed 15/43 physical moves and exact final count3,7. See replay source. Original paper's coordinates respected, no torus wrapping b, a modulo m only. No external contact or firstness claim.

Fail-closed next gate: h5 direct exact-cover at m11,k15 meets row-bound equality and forces all footprints tight under final weight; 484 actual cylinder placements, exact all-branch recursion 1543 states UNSAT; sharp plane 400 placements, one state UNSAT (uncovered cell has no legal tight tile). Thus row LP optimum15/11 is not automatically an attainable exact integer density family; no h5 all-m optimum assertion. This is a genuine exact failure of transferring h3's upper constructor without checking geometry. Full h5 minimum beyond volume attainment remains open here.

## Part 6: conclusion and independent verifier signatures
P08-GEN output signatures:
 (A) closed exact h3 family: lower weight vector/table; upper prototypes E,F,C,G,L, cut [2,1,1], parameter m→m+2, objective +2, proof of cover/constructibility; raw graph replay; wrong cut disconnects. This can feed later exact families if boundary/interface genuinely matches.
 (B) generated stronger h5 lower from tight face, exact volume classification, row-relaxation primal+dual certificates; actual tight integer cover failure at m11 blocks further recurrence. Preserve distinction.
No causal proof-system efficacy claims; strongest direct exact cover found finite bases and negative m11, row LP yields same lower slope. This is proof artifact-level reusable transformation and concrete new theorem, not an experimental comparison of AI agents. 


## Independent root Python verifier
```python
from functools import lru_cache
from itertools import combinations
def nbrs(v):
 a,b,t=v
 return [(a,b,1),(a-1,b,1),(a,b-1,1)] if t==0 else [(a,b,0),(a+1,b,0),(a,b+1,0)]
root=(0,0,0)
S={frozenset([root])}
def row(S):
 lo=min(b for a,b,t in S);hi=max(b for a,b,t in S)
 return tuple(sum((b,t)==(i,k) for a,b,t in S) for i in range(lo,hi+1) for k in range(2))
@lru_cache(None)
def legal(X,r):
 if len(X)==1:return () if r in X else None
 Y=list(X-{r})
 # Last merge onto root. Source subset includes an adjacent source root.
 for k in range(1,len(X)//2+1):
  for z in combinations(Y,k):
   Z=frozenset(z);W=X-Z
   for s in nbrs(r):
    if s not in Z:continue
    B=legal(Z,s)
    if B is None:continue
    A=legal(W,r)
    if A is not None:return A+B+((s,r),)
 return None
profiles={};cnt=[];allshapes=[]
for n in range(1,9):
 src=[X for X in S if legal(X,root) is not None]
 allshapes += src + [frozenset((-a,-b,1-t) for a,b,t in X) for X in src]
 profiles[n]={row(X) for X in src}|{row(frozenset((-a,-b,1-t) for a,b,t in X)) for X in src}
 cnt.append((len(S),len(src),len(profiles[n])))
 if n<8:S={X|{v} for X in S for u in X for v in nbrs(u) if v not in X}
print('plane',cnt,'DP',legal.cache_info())
assert [v[1] for v in cnt]==[1,3,3,13,6,15,12,48]
assert [v[2] for v in cnt]==[2,2,4,7,6,10,10,13]
assert all(len(P)<=8 and sum(P[::2])<=4 and sum(P[1::2])<=4 for Ps in profiles.values() for P in Ps)
for h in range(3,24,2):
 for s,Ps in profiles.items():
  for P in Ps:
   for k in range(h-len(P)//2+1):
    W=sum(((-1)**(k+b))*(P[2*b]+P[2*b+1])+(2*(k+b)-h+1)*(P[2*b+1]-P[2*b]) for b in range(len(P)//2))
    assert W<=(h-2)*(8-s)
W5=[9,0,4,-2,4,4,-2,4,0,9]
V=[5,0,1,-6,1,1,-6,1,0,5]
mx=[];tight=0;ratio=0
for s,Ps in profiles.items():
 vals=[]
 for P in Ps:
  for k in range(5-len(P)//2+1):
   z=(0,)*(2*k)+P+(0,)*(10-len(P)-2*k);w=sum(a*b for a,b in zip(W5,z));vals.append(w)
   orig=sum((-1)**b*(z[2*b]+z[2*b+1])+(2*b-4)*(z[2*b+1]-z[2*b]) for b in range(5))
   slack=3*(8-s)-orig;v=sum(a*b for a,b in zip(V,z))
   assert 4*v<=11*slack
   if not slack:tight+=1
 mx.append(max(vals))
assert mx==[9,9,18,22,22,22,22,22]
print('h5 max',mx,'tight',tight)
# Independent explicit partitions and legal reconstruction; use independently computed root sequences, not author move lists.
proto={'E':[(0,0),(1,0),(-1,1),(0,1)],'F':[(0,0),(1,0)],'C':[(1,0),(0,1),(1,1)],'G':[(1,0),(0,1),(1,1),(0,2)],'L':[(0,0),(1,0),(0,1)]}
moves={}
for k,rc in proto.items():
 X=frozenset((a,b,t) for a,b in rc for t in [0,1])
 for r in X:
  z=legal(X,r)
  if z is not None:moves[k]=z;break
 assert k in moves
def test(m,h,tiles):
 weights={(a,b,t):1 for a in range(m) for b in range(h) for t in range(2)}
 used=set();total=0
 for k,dx,dy in tiles:
  fold=lambda v:((v[0]+dx)%m,v[1]+dy,v[2])
  X=[fold((a,b,t)) for a,b in proto[k] for t in [0,1]]
  assert len(X)==len(set(X)) and set(X).isdisjoint(used) and set(X)<=weights.keys()
  used.update(X)
  for a,b in moves[k]:
   a,b=fold(a),fold(b)
   assert b in {((u[0])%m,u[1],u[2]) for u in nbrs(a)} and weights[a]>0 and weights[b]>=weights[a]
   weights[b]+=weights[a];weights[a]=0;total+=1
 assert len(used)==2*m*h and sum(w>0 for w in weights.values())==len(tiles)
 return total
total=0
for m in range(2,161):
 if m%2==0:tiles=[(k,2*i,dy) for i in range(m//2) for k,dy in [('L',0),('C',1)]]
 else:tiles=[(k,dx,dy) for i in range((m-3)//2) for k,dx,dy in [('E',2*i,0),('F',2*i-1,2)]]+[('C',m-3,1),('F',m-2,0),('G',m-4,0)]
 assert len(tiles)==m;total+=test(m,3,tiles)
print('explicit boards 159 moves',total)
# independent graph literal last-merge with periodic a for actual two counterexample footprints, actual bit-mask input
def tor_replay(m,h,masks):
 def adj(v):return [((a%m),b,t) for a,b,t in nbrs(v) if 0<=b<h]
 @lru_cache(None)
 def go(X,r):
  if len(X)==1:return () if r in X else None
  Y=list(X-{r})
  for k in range(1,len(X)//2+1):
   for z in combinations(Y,k):
    Z=frozenset(z);W=X-Z
    for s in adj(r):
     if s not in Z:continue
     z2=go(Z,s)
     if z2 is None:continue
     z1=go(W,r)
     if z1 is not None:return z1+z2+((s,r),)
 weights={(a,b,t):1 for a in range(m) for b in range(h) for t in range(2)}
 used=set();moves=0
 for mask in masks:
  X=frozenset((a,b,t) for a,b,t in weights if mask>>(2*(b*m+a)+t)&1)
  assert X and not (X&used);used.update(X)
  seq=next((z for r in X if (z:=go(X,r)) is not None),None);assert seq is not None
  for a,b in seq:
   assert b in adj(a) and 0<weights[a]<=weights[b];weights[b]+=weights[a];weights[a]=0;moves+=1
 assert len(used)==2*m*h and sum(w>0 for w in weights.values())==len(masks)
 return moves
print('tiny counterexample independent moves',tor_replay(3,3,[199875,828,61440]),tor_replay(5,5,[789519,66496,12644400,52059832320,32993938767872,528247154540544,564606740201472]))

# Independent tight actual cover at h5 m11 and row LP certificate.
m=11; h=5; full=(1<<(2*m*h))-1
placements=set()
for X in allshapes:
 for dx in range(m):
  for dy in range(-min(b for a,b,t in X), h-max(b for a,b,t in X)):
   Y={((a+dx)%m,b+dy,t) for a,b,t in X}
   if len(Y)!=len(X):continue
   if sum(W5[2*b+t] for a,b,t in Y)!=22:continue
   placements.add(sum(1<<(2*(b*m+a)+t) for a,b,t in Y))
bycell=[[x for x in placements if x>>i&1] for i in range(2*m*h)]
@lru_cache(None)
def exact(free):
 if free==0:return True
 opts=min(([x for x in bycell[i] if x&free==x] for i in range(2*m*h) if free>>i&1),key=len)
 return any(exact(free^x) for x in opts)
assert not exact(full)
print('tight actual cover',len(placements),'states',exact.cache_info().misses)
# Row relaxation exact feasible primal
reps=[[0,0,0,0,0,0,0,1,1,2],[0,0,0,0,0,0,0,1,2,2],[2,1,2,2,0,0,0,0,0,0],[0,1,2,1,2,2,0,0,0,0],[0,0,0,0,0,1,2,1,2,2]]
rowset={(0,)*(2*k)+P+(0,)*(10-len(P)-2*k) for Ps in profiles.values() for P in Ps for k in range(5-len(P)//2+1)}
assert all(tuple(r) in rowset and tuple(r[::-1]) in rowset for r in reps)
co=[1,1,3,4,6]
assert [sum(c*(r[i]+r[9-i]) for c,r in zip(co,reps)) for i in range(5)]==[22]*5
print('row primal exact scale22',sum(co))
# Independent direct cut enumeration from two frozen raw tilings
from itertools import product
old=[789519,808452096,251854848,960,12644400]
new=[201375759,3299340189696,1030842482688,15360,983280,16106127360,51555336960]
def frommask(x,m):return [(a,b,t) for a in range(m) for b in range(3) for t in range(2) if x>>(2*(b*m+a)+t)&1]
def mapped(x,c):return sum(1<<(2*(b*7+a+2*(a>=c[b]))+t) for a,b,t in frommask(x,5))
assert tor_replay(5,3,old)==25 and tor_replay(7,3,new)==35
cuts=[c for c in product(range(6),repeat=3) if all(mapped(x,c) in new for x in old)]
assert cuts==[(2,1,1)];print('unique seam',cuts, 'new tiles',sorted(set(new)-{mapped(x,cuts[0]) for x in old}))
```

## Original reproducible JS solver/extraction checker
```js
// All calculations are deterministic and local. No dependencies. Run with Node.
const gen=(()=>{const key=(a,b,t)=>`${a},${b},${t}`, un=s=>s.split(",").map(Number), n=(t)=>t===0?[[0,0,1],[-1,0,1],[0,-1,1]]:[[0,0,0],[1,0,0],[0,1,0]];const T=Array.from({length:2},(_,t)=>Array.from({length:9},(_,s)=>new Map));for(let t=0;t<2;t++)T[t][1].set(key(0,0,t),[key(0,0,t)]);for(let s=1;s<=7;s++)for(let t=0;t<2;t++)for(let X of T[t][s].values())for(let [a,b,u]of n(t))for(let k=1;k<=s&&s+k<=8;k++)for(let Y of T[u][k].values()){let Z=Y.map(z=>{let[x,y,w]=un(z);return key(x+a,y+b,w)});if(Z.some(z=>X.includes(z)))continue;let A=[...X,...Z].sort();T[t][s+k].set(A.join(";"),A);}
let P=Array.from({length:9},()=>new Map);for(let s=1;s<=8;s++)for(let t=0;t<2;t++)for(let X of T[t][s].values()){let B=X.map(un),lo=Math.min(...B.map(x=>x[1])),hi=Math.max(...B.map(x=>x[1])),C=Array.from({length:2*(hi-lo+1)},()=>0);for(let [a,b,w]of B)C[2*(b-lo)+w]++;P[s].set(C.join(","),C);}
return {counts:T.map(row=>row.map(x=>x.size)),profiles:P.map(x=>[...x.values()]),trees:T.map(row=>row.map(x=>[...x.values()]))};});
const independent=(()=>{const key=(a,b,t)=>`${a},${b},${t}`,un=s=>s.split(",").map(Number),adj=z=>{let[a,b,t]=un(z);return t===0?[key(a,b,1),key(a-1,b,1),key(a,b-1,1)]:[key(a,b,0),key(a+1,b,0),key(a,b+1,0)]};let C=Array.from({length:9},()=>new Map),R=Array.from({length:9},()=>new Map),memo=new Map,profiles=Array.from({length:9},()=>new Set);C[1].set("0,0,0",["0,0,0"]);function can(X,r){if(X.length===1)return X[0]===r;let K=r+":"+X.join(";");if(memo.has(K))return memo.get(K);let A=X.filter(x=>x!==r);for(let B=1;B<(1<<A.length);B++){let Y=A.filter((_,i)=>B>>i&1),Z=X.filter(x=>!Y.includes(x));if(Y.length>Z.length)continue;if(!can(Z,r))continue;for(let c of adj(r))if(Y.includes(c)&&can(Y,c)){memo.set(K,true);return true;}}memo.set(K,false);return false;}
for(let s=1;s<=8;s++){for(let X of C[s].values()){if(can(X,"0,0,0")){R[s].set(X.join(";"),X);let B=X.map(un),lo=Math.min(...B.map(x=>x[1])),hi=Math.max(...B.map(x=>x[1]));for(let flip of [0,1]){let P=Array(2*(hi-lo+1)).fill(0);for(let [a,b,t]of B){let i=flip?hi-b:b-lo,u=flip?1-t:t;P[2*i+u]++;}profiles[s].add(P.join(","));}}if(s<8)for(let x of X)for(let y of adj(x))if(!X.includes(y)){let A=[...X,y].sort();C[s+1].set(A.join(";"),A);}}}
return {connected:C.map(x=>x.size),rooted:R.map(x=>x.size),profiles:profiles.map(x=>[...x]),memo:memo.size};});
const actual=((data,m,h,wrap=true,k0=null)=>{let M=new Map;const pc=x=>{let k=0;while(x){x&=x-1n;k++}return k};let N=2*m*h,all=(1n<<BigInt(N))-1n;for(let t=0;t<2;t++)for(let s=1;s<=8;s++)for(let X of data.trees[t][s]){let A=X.map(z=>z.split(",").map(Number)),lo=Math.min(...A.map(x=>x[1])),hi=Math.max(...A.map(x=>x[1]));for(let b=-lo;b<h-hi;b++)for(let a=0;a<m;a++){let z=0n;if(!wrap&&A.some(([x,y,u])=>x+a<0||x+a>=m))continue;for(let [x,y,u]of A)z|=1n<<BigInt(2*((y+b)*m+((x+a)%m+m)%m)+u);if(pc(z)!==s)continue;M.set(z,{s,z});}}
const T=[...M.values()],opts=Array.from({length:N},(_,i)=>T.filter(t=>t.z>>BigInt(i)&1n));let memo=new Set,n=0;
function go(A,k){let S=pc(A);if(k===0)return S===0?[]:null;if(S<k||S>8*k)return null;let key=k+":"+A.toString();if(memo.has(key))return null;let L=null;for(let i=0;i<N;i++)if(A>>BigInt(i)&1n){let C=opts[i].filter(t=>t.s>=8-(8*k-S)&&(A&t.z)===t.z);if(L===null||C.length<L.length)L=C;if(L.length===0)break;}n++;L.sort((a,b)=>b.s-a.s);for(let t of L){let z=go(A^t.z,k-1);if(z!==null)return [t.z.toString(),...z]}memo.add(key);return null}
let k=k0??Math.ceil(m*h/4),w=go(all,k);return {m,h,N,placements:T.length,counts:Array.from({length:8},(_,i)=>T.filter(t=>t.s===i+1).length),k,n,memo:memo.size,solution:w}});
const tightActual=((data,m,h,wrap=true,k0=null)=>{let M=new Map;const pc=x=>{let k=0;while(x){x&=x-1n;k++}return k};let N=2*m*h,all=(1n<<BigInt(N))-1n;for(let t=0;t<2;t++)for(let s=1;s<=8;s++)for(let X of data.trees[t][s]){let A=X.map(z=>z.split(",").map(Number)),lo=Math.min(...A.map(x=>x[1])),hi=Math.max(...A.map(x=>x[1]));for(let b=-lo;b<h-hi;b++)for(let a=0;a<m;a++){let z=0n;if(!wrap&&A.some(([x,y,u])=>x+a<0||x+a>=m))continue;for(let [x,y,u]of A)z|=1n<<BigInt(2*((y+b)*m+((x+a)%m+m)%m)+u);if(pc(z)!==s)continue;M.set(z,{s,z});}}
const V=[5,0,1,-6,1,1,-6,1,0,5];const T=[...M.values()].filter(t=>{let W=0,Y=0;for(let i=0;i<N;i++)if(t.z>>BigInt(i)&1n){let b=Math.floor(i/(2*m)),u=i%2;W+=(b%2?-1:1)+(2*b-h+1)*(u?1:-1);Y+=V[2*b+u];}return 4*Y===11*(3*(8-t.s)-W);}),opts=Array.from({length:N},(_,i)=>T.filter(t=>t.z>>BigInt(i)&1n));let memo=new Set,n=0;
function go(A,k){let S=pc(A);if(k===0)return S===0?[]:null;if(S<k||S>8*k)return null;let key=k+":"+A.toString();if(memo.has(key))return null;let L=null;for(let i=0;i<N;i++)if(A>>BigInt(i)&1n){let C=opts[i].filter(t=>t.s>=8-(8*k-S)&&(A&t.z)===t.z);if(L===null||C.length<L.length)L=C;if(L.length===0)break;}n++;L.sort((a,b)=>b.s-a.s);for(let t of L){let z=go(A^t.z,k-1);if(z!==null)return [t.z.toString(),...z]}memo.add(key);return null}
let k=k0??Math.ceil(m*h/4),w=go(all,k);return {m,h,N,placements:T.length,counts:Array.from({length:8},(_,i)=>T.filter(t=>t.s===i+1).length),k,n,memo:memo.size,solution:w}});
const rowDP=((P,m,h)=>{let T=[];for(let s=1;s<=8;s++)for(let p of P[s])for(let k=0;k+p.length/2<=h;k++){let a=Array(h*2).fill(0);a.splice(2*k,p.length,...p);if(a.some(x=>x>m))continue;let w=0;for(let b=0;b<h;b++)w+=(b%2?-1:1)*(a[2*b]+a[2*b+1])+(2*b-h+1)*(a[2*b+1]-a[2*b]);T.push({s,a,w});}let opts=Array.from({length:2*h},(_,i)=>T.filter(t=>t.a[i]));let memo=new Set,n=0;function go(A,k){let S=A.reduce((a,b)=>a+b,0);if(k===0)return S===0?[]:null;if(S<k||S>8*k)return null;let w=0;for(let b=0;b<h;b++)w+=(b%2?-1:1)*(A[2*b]+A[2*b+1])+(2*b-h+1)*(A[2*b+1]-A[2*b]);if(w>(h-2)*(8*k-S))return null;let key=k+":"+A.join(",");if(memo.has(key))return null;let i=-1,L=null;for(let a=0;a<A.length;a++)if(A[a]){let C=opts[a].filter(t=>t.s>=8- (8*k-S)&&t.a.every((x,j)=>x<=A[j]));if(L===null||C.length<L.length){L=C;i=a;}}n++;for(let t of L){let z=go(A.map((x,j)=>x-t.a[j]),k-1);if(z!==null)return [t,...z];}memo.add(key);return null;}let k=Math.ceil(m*h/4);let w=go(Array(2*h).fill(m),k);return {m,h,k,n,memo:memo.size,solution:w}});
const proto=(R=>{let A=R.flatMap(([a,b])=>[[a,b,0],[a,b,1]]),N=A.length,adj=A.map(([a,b,t])=>A.map(([x,y,u],i)=>t!==u&&(t===0?((x===a&&y===b)||(x===a-1&&y===b)||(x===a&&y===b-1)):((x===a&&y===b)||(x===a+1&&y===b)||(x===a&&y===b+1)))?i:-1).filter(x=>x>=0));let pc=x=>{let k=0;while(x){x&=x-1;k++}return k},M=new Map;function can(S,r){if(S===1<<r)return [];let K=S+":"+r;if(M.has(K))return M.get(K);let R=S^(1<<r);for(let B=R;B;B=(B-1)&R){let X=S^B;if(pc(B)>pc(X))continue;for(let c of adj[r])if(B>>c&1){let x=can(X,r),y=can(B,c);if(x!==null&&y!==null){let z=[...x,...y,[c,r]];M.set(K,z);return z}}}M.set(K,null);return null;}for(let r=0;r<N;r++){let X=can((1<<N)-1,r);if(X!==null){let w=Array(N).fill(1);for(let [a,b]of X){if(!adj[a].includes(b)||!w[a]||!w[b]||w[a]>w[b])throw Error('bad');w[b]+=w[a];w[a]=0;}return {R,root:A[r],moves:X.map(([a,b])=>[A[a],A[b]])};}}return null});
const h3=((P,m)=>{let Q=[];if(m%2===0){for(let a=0;a<m;a+=2)Q.push(["L",a,0],["C",a,1]);}else{for(let i=0;i<=(m-5)/2;i++)Q.push(["E",2*i,0],["F",2*i-1,2]);Q.push(["C",m-3,1],["F",m-2,0],["G",m-4,0]);}let N=6*m,w=Array(N).fill(1),used=new Set,moveCount=0;const coord=([x,y,t],a,b)=>[(x+a+m)%m,y+b,t],id=([a,b,t])=>2*(b*m+a)+t,adj=(x,y)=>{let [a,b,t]=x,[c,d,u]=y;if(t===u)return false;if(t===1)return adj(y,x);return c===a&&d===b||c===(a-1+m)%m&&d===b||c===a&&d===b-1;};for(let [name,a,b]of Q){let t=P[name];for(let [x,y]of t.R)for(let u=0;u<2;u++){let z=id(coord([x,y,u],a,b));if(z<0||z>=N||used.has(z))throw Error('cover');used.add(z);}for(let [x,y]of t.moves){let a1=coord(x,a,b),b1=coord(y,a,b),i=id(a1),j=id(b1);if(!adj(a1,b1)||!w[i]||!w[j]||w[i]>w[j])throw Error('illegal');w[j]+=w[i];w[i]=0;moveCount++;}}if(used.size!==N||w.filter(x=>x).length!==m||w.reduce((a,b)=>a+b,0)!==N)throw Error('bad total');return {m,tiles:Q.length,moveCount,sizes:w.filter(x=>x).sort((a,b)=>a-b)}});
const cut=((oldm,newm,oldsol,newsol,h=3)=>{let d=newm-oldm,decode=(x,m)=>{let a=[];for(let i=0;i<2*m*h;i++)if(BigInt(x)>>BigInt(i)&1n)a.push([Math.floor(i/2)%m,Math.floor(i/(2*m)),i%2]);return a},encode=(A,m)=>A.reduce((z,[a,b,t])=>z|(1n<<BigInt(2*(b*m+a)+t)),0n).toString(),old=oldsol.map(x=>decode(x,oldm)),all=new Set(newsol),hits=[];function rec(C){if(C.length===h){let im=old.map(A=>encode(A.map(([a,b,t])=>[a+(a>=C[b]?d:0),b,t]),newm));if(im.every(z=>all.has(z))&&new Set(im).size===old.length){let inserted=newsol.filter(x=>!im.includes(x));hits.push({C,inserted,patch:inserted.map(x=>decode(x,newm))})}return}for(let k=0;k<=oldm;k++)rec([...C,k]);}rec([]);return hits});
const literal=((m,h,sol)=>{let N=2*m*h,adj=Array.from({length:N},()=>[]),id=(a,b,t)=>b<0||b>=h?-1:2*(b*m+(a%m+m)%m)+t;for(let b=0;b<h;b++)for(let a=0;a<m;a++)for(let [x,y]of [[a,b],[a-1,b],[a,b-1]]){let u=id(a,b,0),v=id(x,y,1);if(v>=0){adj[u].push(v);adj[v].push(u)}}let all=(1n<<BigInt(N))-1n,U=0n,ar=Array(N).fill(1),moves=[],sizes=[],roots=[],M=new Map;let pc=x=>{let k=0;while(x){x&=x-1n;k++}return k};function can(S,r){if(S===1n<<BigInt(r))return [];let K=S.toString()+":"+r;if(M.has(K))return M.get(K);let R=S^(1n<<BigInt(r));for(let B=R;B;B=(B-1n)&R){let A=S^B;if(pc(B)>pc(A))continue;for(let c of adj[r])if(B>>BigInt(c)&1n){let x=can(A,r),y=can(B,c);if(x!==null&&y!==null){let z=[...x,...y,[c,r]];M.set(K,z);return z}}}M.set(K,null);return null;}
for(let z of sol){let S=BigInt(z);if(U&S)throw Error('overlap');U|=S;let found=null,r=-1;for(let i=0;i<N;i++)if(S>>BigInt(i)&1n){let v=can(S,i);if(v!==null){found=v;r=i;break}}if(found===null)throw Error('not constructible');sizes.push(pc(S));roots.push(r);for(let [a,b]of found){if(!adj[a].includes(b)||ar[a]<=0||ar[b]<=0||ar[a]>ar[b])throw Error('illegal move');moves.push([a,b,ar[a],ar[b]]);ar[b]+=ar[a];ar[a]=0;}}
if(U!==all)throw Error('not cover');return {m,h,tiles:sol,sizes,roots,moves,final:ar.map((x,i)=>[i,x]).filter(x=>x[1]),count:ar.filter(x=>x).length,memo:M.size}});
const data=gen(),P=data.profiles,I=independent();
if(!I.profiles.every((L,i)=>L.length===P[i].length&&L.every(x=>P[i].some(y=>y.join(",")===x))))throw Error("profile mismatch");
console.log("INDEPENDENT",JSON.stringify({counts:data.counts,connected:I.connected,rooted:I.rooted,profiles:P.map(x=>x.length),memo:I.memo}));
for(let h of [3,5]){let table=[];for(let s=1;s<=8;s++){let vals=[],Vmax=-Infinity;for(let p of P[s])for(let k=0;k+p.length/2<=h;k++){let w=0,v=0;for(let i=0;i<p.length/2;i++){let b=k+i,u=p[2*i],d=p[2*i+1];w+=(b%2?-1:1)*(u+d)+(2*b-h+1)*(d-u);if(h===5)v+=u*[9,0,4,-2,4,4,-2,4,0,9][2*b]+d*[9,0,4,-2,4,4,-2,4,0,9][2*b+1];}if(w>(h-2)*(8-s))throw Error("weight");if(h===5&&v>22)throw Error("second dual");vals.push(w);Vmax=Math.max(Vmax,v);}table.push([s,vals.length,Math.max(...vals),Vmax]);}console.log("WEIGHT",h,table);}
const R={E:[[0,0],[1,0],[-1,1],[0,1]],F:[[0,0],[1,0]],C:[[1,0],[0,1],[1,1]],G:[[1,0],[0,1],[1,1],[0,2]],L:[[0,0],[1,0],[0,1]]};
const prototypes=Object.fromEntries(Object.entries(R).map(([k,v])=>[k,proto(v)]));
let boards=0,moves=0;for(let m=2;m<=100;m++){let r=h3(prototypes,m);boards++;moves+=r.moveCount;}console.log("H3_REPLAY",boards,moves);
let a=actual(data,5,3,true,5),b=actual(data,7,3,true,7),c=actual(data,9,3,true,9);
console.log("CUT",JSON.stringify({a,b,c,discovery:cut(5,7,a.solution,b.solution),heldout:cut(7,9,b.solution,c.solution)}));
let x=actual(data,3,3,true,3),y=actual(data,5,5,true,7);
console.log("POSITIVE_COUNTEREXAMPLES",JSON.stringify({x,y,replayX:literal(3,3,x.solution),replayY:literal(5,5,y.solution)}));
for(let [m,h] of [[3,3],[3,5],[5,5],[9,5]])console.log("ROW_DP",JSON.stringify(rowDP(P,m,h)));
for(let wrap of [true,false])console.log("H5_M11_TIGHT",JSON.stringify(tightActual(data,11,5,wrap,15)));
const v=[[2,1,1,0,0],[2,2,1,0,0],[2,1,2,2,0],[0,1,2,1,4],[2,2,1,2,1]],coef=[1,1,3,4,6];
if(v[0].map((_,j)=>v.reduce((z,a,i)=>z+coef[i]*a[j],0)).some(x=>x!==22))throw Error("fractional donor");
console.log("ROW_LP_PRIMAL",JSON.stringify({pairedRows:v,coefOver11:coef,objective:"15/11"}));
const shifted=[];for(let s=1;s<=8;s++)for(let p of P[s])for(let k=0;k+p.length/2<=5;k++){let a=Array(10).fill(0);a.splice(2*k,p.length,...p);let w=0;for(let b=0;b<5;b++)w+=(b%2?-1:1)*(a[2*b]+a[2*b+1])+(2*b-4)*(a[2*b+1]-a[2*b]);shifted.push({s,a,w,slack:3*(8-s)-w});}
const tf=shifted.filter(t=>t.slack===0),V=[5,0,1,-6,1,1,-6,1,0,5],dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
if(tf.length!==20||shifted.some(t=>4*dot(t.a,V)>11*t.slack))throw Error("second generated dual");
console.log("TIGHT_FACE",tf.length,"DUAL",V,"MAX_RATIO",Math.max(...shifted.filter(t=>t.slack>0).map(t=>dot(t.a,V)/t.slack)));
let neg=51552387840n,pts=[];for(let i=0;i<42;i++)if(neg>>BigInt(i)&1n)pts.push([Math.floor(i/2)%7,Math.floor(i/14),i%2]);
const edge=(x,y)=>x[2]===y[2]?false:x[2]===1?edge(y,x):((x[0]===y[0]&&x[1]===y[1])||((x[0]+6)%7===y[0]&&x[1]===y[1])||(x[0]===y[0]&&x[1]-1===y[1]));
let S=new Set(pts.map((_,i)=>i)),comps=[];while(S.size){let u=[...S][0],Q=[u];S.delete(u);for(let j=0;j<Q.length;j++)for(let k of [...S])if(edge(pts[Q[j]],pts[k])){S.delete(k);Q.push(k)}comps.push(Q.length);}
if(comps.length!==3)throw Error("negative cut");
console.log("MUTATED_CUT_COMPONENTS",comps);

```
