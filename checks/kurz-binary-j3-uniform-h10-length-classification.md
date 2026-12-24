# Exact binary additive code length classification for Δ=2^(h+3), h≥10
Primary Kurz arXiv:2611.41770v2 Prop5.24 (g=0 only), Remark E.2 explicit open odd g1 family for h6..8. This extends earlier fixed h9 constructions to all h≥10 (and +37 h≥8) via nilpotent and trace-family geometry. We do NOT assume or claim necessary-semigroup classification for j3 beyond checked finite h; here actual specific lengths only. Earlier j2 exact all h≥5 separately frozen. Even h prior scalar implications checked separately where applicable; odd h with gcd(h,h+3)>1 still not automatically scalar prior. 

Let Q=2^h, Δ=8Q, V=S_(2h+3), H=S_(2h−3), D'=S_(2h−2), A=S_(h+3), E=S_(h+2), B=S_(h+1), F'=S_(2h+2), F=S_(2h+1). Put c=h−3. R=A⊥≤P=E⊥≤T=B⊥ inside H*, dims c−3,c−2,c−1 respectively; H dim2c+3. Target point type χV+2dχ_F'+4eχ_F+Qχ_A+2Q(1−d)χ_E+4Q(1−e)χ_B+32χ_D'. This is exact old g0 Prop5.24 with final term replaced by32χ_D', point mass increases32(Q−1), point divisibility2^(2h+2) unchanged. Desired code n=40Q+33+2d+4e. h-partition by below.

## Shared outer nilpotent layers
If d1/e1 remove 2 ordinary graph partitions F'\E (8Q blocks) and/or4 F\B (8Q). V\H outer6: A_V dimh−6, field dimh+3, variation φ rankh−6, ψ outer6 independent; exceptional A_V*=R. 8Q varying graph blocks, character load8 off R. D'\H outer1, split H=A0⊕A_{k+1}⊕B1⊕B_k with A0=B1 field F_(2^(h−2−k)), A extra k+1, B extra k. k=4 for +33,+35,+39 (h≥10 ensures field dim≥k), k=3 for +37 (h≥8). π rankk projection from field to B_k. N_a(s)=(0,π(a0*s1)), nilpotent square0. t from all scalars in GF(2^(k+1)) on A_{k+1}, projected rankk to B_k, each repeated 32/2^(k+1). For each t and s∈B1⊕B_k, graph over A and q∈F2 of t(a_extra)+N_a(s)+q s. At q1 I+N_a invertible, gives exact single cover D'\H per family. 32*(Q/4)=8Q outer blocks. Dual char load per kernel incidence1/2; when v_Bk≠0, s1 uniquely solves field pairing equation, s_extra arbitrary2^k; each u_extra occurs exactly32/2^(k+1) t, thus total8. When v_Bk=0, only u=0 nonzero v_B1 (high subspace Z=B1*) contributes total4Q (32*Q/8), otherwise0. So c_D=8(χ_H*−χ_H0)+4Qχ_Z, H0=v_Bk0 dimension2c+3−k. Align Z=R for k4, Z=P for k3; choose remaining flags T in H0. Residual primal M=33χ_H+Qχ_A+aχ_E+bχ_B−Σ V,D kernels, a=2d+2Q(1−d),b=4e+4Q(1−e), residual n_M=(24−8d−8e)Q+33+2d+4e. Dual formula (hat M+n_M)/Q gives
λ=(17−6d−4e)χ_H*+8χ_H0+(8Q+8)χ_R+a_Pχ_P+a_Tχ_T−4Qχ_Z,
a_P=8 if d1 else8Q; a_T=8 if e1 else8Q. Need c-space partition λ. This precisely differs from old fixed 32 graph units.

## Common graph unit and trace packets
For quotient subspace U≤H*/H0 of dim j, preimage S=H0+U. Fixed kernel L≤H0 dim c−j, field quotient H0/L, all graph scalar maps from U, gives χ_S−χ_H0+2^(dim H0−dim L)χ_L. Varying full-rank kernel: split H0=A'_(c−j)⊕B'_(dim H0−c+j), field B', rank φ full, ψ j independent; graph gives χ_S−χ_B' (outside exact, kernel population χ_H0−χ_B'). This requires field dim≥c, holds in cases below. Choose common B' for equal j and nested for different j, all containing R,P,T as needed. If H0 dim2c−1 (k4), trace family on H0=T_(c−1)⊕Y_c using field GF(2^c) and θ trace1: all nonzero a give c-space X_a={(x,a x+ε aθ):Tr x=0, ε∈F2}. Point type sum_a χ_Xa=2χ_H0−2χ_T−χ_Y, proven by field multiplication permutations. Thus n copies consume2nχ_H0−2nχ_T−nχ_Y; remove n copies Y from residual. Local partitions then via line duality in B0 dimc+2. All field graph and trace packets fully explicit.

## +39, d=e=1, k4
λ=7χ_H+8χ_H0+(4Q+8)χ_R+8χ_P+8χ_T. H/H0 dim4. Take all15 quotient hyperplanes dim3, coverage7 at each nonzero quotient point. Eight fixed R units (each Q/2 graphs) contribute4Qχ_R, seven varying units χ_S−χ_B0 with B0 dimc+2. Residual8χ_H0+7χ_B0+8R+8P+8T. Four trace families plus4Y leave7χ_B0+8R+8P+16T. In B0 dual lines point type χ_R⊥+2χ_P⊥+8χ_T⊥ (dims5,4,3; constant cancellation using n39). Partition R⊥ outside T⊥ by8 lifted lines; then2 spreads in P⊥ (10 lines) and3 copies all7 Fano lines of T⊥ (21), total39. Annihilators c-spaces. Total dual15Q/2 +4(2^c−1)+4+39=8Q+39.

## +35, d1e0, k4
λ=11χ_H+8χ_H0+(4Q+8)χ_R+8χ_P+8Qχ_T. Quotient F2^4 take14 distinct hyperplanes (omit U), 8 fixed R,6 varying B0. Coverage6 on U,7 elsewhere. Choose a line inside U; one varying j2 unit with B1 dimc+1 nested B0 and containing T covers one at its three points. Remaining singleton multiplicities 4 or5 sum64, exact nonnegative. Every singleton fixed T vertex j1, graph countQ/8 each, collectively8Qχ_T. Residual12χ_H0+6χ_B0+χ_B1+8R+8P. Six trace families+6Y leave6χ_B0+χ_B1+8R+8P+12T. In B0 dual line weight χ_R⊥+2χ_P⊥+6χ_T⊥+2χ_B1⊥, last a point in T⊥. Partition R⊥ outside T⊥ by8 lines, 2 spreads P⊥ (10), two full Fano line copies T⊥ (14), plus three Fano lines through B1⊥ (covers χ_T⊥+2χ_point). Total35. Graph counts14Q/2+Q/4+64Q/8 plus6*2^c+35 =16Q+35.

## +33, d=e=0, k4
λ=17χ_H+8χ_H0+(4Q+8)χ_R+8Qχ_P+8Qχ_T. Quotient F2^4 choose13 distinct hyperplanes (8 fixed R,5 varying B0). Choose33 lines via6 copies of 2-spread (30) plus3 arbitrary distinct lines (32 fixed P,1 varying B1). Combined coverage per quotient point≤7+9=16<17. Remaining singleton slots total17*15−13*7−33*3=65, nonnegative. Pick64 fixed T,1 varying B2. B0,B1,B2 dims c+2,c+1,c nested containing T. Fixed loads consume4Q R,8Q P,8Q T. Residual18χ_H0+5χ_B0+χ_B1+χ_B2+8R. Nine trace families+9Y gives5χ_B0+χ_B1+χ_B2+8R+18T. B0 dual line λ=χ_R⊥+9χ_T⊥+2χ_B1⊥+χ_B2⊥; last a line. Partition 8 MRD lines outside T⊥,3 full Fano copies (21), three Fano lines through B1⊥ point, plus B2⊥ line=33. Counts13Q/2+33Q/4+65Q/8 +9*2^c+33=24Q+33.

## +37, d0e1, k3
λ=13χ_H+8χ_H0+(8Q+8)χ_R+4Qχ_P+8χ_T. H0 dim2c, quotient F2^3. Eight fixed P line units (all seven lines + repeat a line U), graph countQ/2 each, consume4Q P; coverage3 except4 on U. Nine full quotient3 units, eight fixed R (Q each→8Q R), one varying B0 dimc+3. Outside coverage12 except13 on U. Four leftover singleton points (outside U) each varying j1 with common B1 dimc+1 nested B0 containing T. Residual16χ_H0+χ_B0+4χ_B1+8R+8T. Remove16 c-spreads of H0. Partition B0\B1 through R: quotient by R has dimension6, inner B1/R dim4, outer2. Split inner A1⊕GF8, scalar graph φ rank1, ψ outer2 independent, 8 graph 3-spaces, preimage through R gives c-spaces. Inner kernel population χ_B1−χ_D0+8χ_R (D0/R=GF8 inner3, D0 dimc), because outside R graphs cover A1≠0 once, R itself every block. Residual4χ_B1+χ_D0+8χ_T. B1 dimc+1, dual points χ_D0⊥+4χ_T⊥ nonnegative, so choose corresponding13 hyperplanes. Counts8*(Q/2)+9Q+4*(Q/4)+16*(2^c+1)+8+13 =16Q+37. (Four singleton varying graph field B1 dimc+1=h−2, countQ/4 each; exactly.)

Every case gives complete c-space partition of exact λ, annihilators in H give h-spaces, append outer blocks to get faithful Δ-divisible code. The three k4 cases require h≥10; +37 k3 requires h≥8. For h7,9 earlier explicit solutions exist, h6/8 even remaining not claimed fully here. Full h11 interface checks pending append. No general j3 generator classification claimed until independent necessary semigroup proof for larger h.

## Independent exact local interface controls
Actual h9 +37 k3: dual8229,n20517,kernel mass1073152, badDualRank0,dualMismatch0,badKernelRank0,primalMismatch0. Actual h11 +33 k4: dual49185,n81953,kernel mass17268736, all four errors0. h11 +37 k3: dual32805,n81957, same mass, all four errors0. h11 +39 k4: dual16423,n81959, same mass, all four errors0. h11 +35 k4: dual32803,n81955, local35,singles64,badDualRank0,dualMismatch0,primalMismatch0,kernel mass17268736. Initial +35 checker omitted two P⊥ 2-spread repetitions (10 local lines), causing n81945 and1023 dual mismatches; corrected independent replay includes them exactly per hand proof and passes. Negative control retained, not proof error. Each actual dual c-space point sum compared all H* points; independently enumerated all V,D outer kernel point counts and Walsh of dual point sum to verify residual primal H interface. Outer graph bijections proved algebraically; no full ambient word enumeration for h11 this large. Coordinate packing: R,P,T nested highest bits in H; k4 A basis low h−3 bits plus two bits immediately below R, B2 four middle bits just below these, B1=R. k3 A basis low h−2 bits plus bit immediately below P, B2 three middle bits below that, B1=P. H0=A plus B1. B0,B1,B2 inner complement choices contain T and first unused H0 basis directions, nested. Trace basis absolute trace-zero field elements, θ first trace1; field polynomials 14:16427 verified all inverses; other masks prior. For h11 k4, all flags, coverage slots and local annihilator counts exact. The necessary-semigroup proof now separate given in the next section establishes G19 all h≥6; hence actual full classification h≥10 (also h7/h9 earlier), h6/8 remaining actual odd gaps not claimed.


# Exact binary j3 N1/N2 numerical semigroup for every h≥6
Primary Kurz arXiv:2611.41770v2 §5.3 (N1,N2 and Apéry), Remark E.2 states 19-generator format only h6..8 and notes general j≤q formula fails j3. Here uniform elementary proof beyond finite computation. This is necessary semigroup, not existence until all generators constructed; our separate nilpotent/trace proofs supply all h≥10, and earlier h7,h9 actual; h6/8 still separate. No all-h below6 claim.

Set Q=2^h≥64, Δ=8Q. N1: (Q−1)n belongs to L_2^(2h+2), i.e. binary S-adic leading coeff nonnegative. N2: n≡ρ mod Δ, 0<ρ<Δ implies n>Qρ. Proposed 19 generators: Δ, M=Q²+Q+1, and 17 residue/quotient pairs (ρ,k): (8,1),(4,3),(20,3), and (r,5) for r∈{1,2,3,5,6,7,18,22,33,34,35,37,38,39}. This is exactly format stated in Remark E.2. Note Δ+8 pair ratio exact8; M=(Q/8)Δ+(Q+1).

## Binary S-adic criterion for small residues
Let x=(Q−1)n, r_exp=2h+2, 2^r_exp=4Q². Lower S-adic digit weights 2^(r_exp+1)−2^i are congruent −2^i mod2^r_exp. Thus lower digits are binary digits of y=(-x) mod4Q², and leading coefficient equals (x+y)/(4Q²)−2 wt(y). For n=ρ+kΔ with 1≤ρ<40, k≥ceil(ρ/8) by N2 because ρ<Q. For k≤8 (enough by table), t=8k−ρ≥0, y=tQ+ρ (<4Q²), and x=8kQ²−tQ−ρ, so N1 iff k≥wt(ρ)+wt(8k−ρ). This exact criterion is independent of h≥6. All proposed small pairs satisfy N1,N2; Δ likewise (ρ0,k1 gives y=8Q and leading0), M realized by source field reduction PG(2,F_Q), weights Q² divisible Δ, hence N1,N2. Source proves N1,N2 semigroup addition-closed.

## All ρ≥40 attain N2 exactly
Write ρ=8u+s, 0≤s<8. N2 minimum k= floor((Q−1)ρ/(8Q))+1. If ρ≥s(Q+1), then k=u (since s<8, ρ/Q<8, and inequality strict at rho=s(Q+1) if s>0; s0 trivial). Produce exact n using s copies M and j copies Δ+8, where j=u−sQ/8≥0. Total residue s(Q+1)+8j=ρ and quotient sQ/8+j=u, no wrap. Otherwise ρ<s(Q+1), residue mod8 forces ρ≤sQ−8+s<sQ, so k=u+1. Choose base with same residue mod8 and quotient overhead1: s4 use (20,3), other s>0 use (32+s,5); s0 cannot occur in this branch. Since ρ≥40, subtract base residue nonnegative and divisible8, fill with Δ+8. Total quotient u+1 exactly. Thus N2 minimum achievable in semigroup generated by G for every large residue; no further N1 penalty.

## Small exact DP and minimality
For 1≤ρ<40, compute minimum k using small criterion and compare DP for exact residue sums of 17 small pairs. Both agree; max min k=8. Table by residue1..39: [5,5,5,3,5,5,5,1,6,6,6,4,6,6,6,2,7,5,7,3,7,5,7,3,8,6,8,4,8,6,8,4,5,5,5,5,5,5,5]. Hence every Apéry minimum is in generated semigroup, all others by Δ addition. For irreducibility each small generator omitted from DP has strictly higher minimal quotient (or infinity): pairs in above order (8,4,20,1,2,3,5,6,7,18,22,33,34,35,37,38,39) alternative costs [6,10,5,∞,10,10,8,8,8,7,7,9,7,9,8,7,8]. No M can appear in decomposition of small generators since Q≥64 ⇒ M>5Δ+39. No wrap in such decomposition because small residue≤8k and total k≤5 ⇒sum residue≤40<Δ. Δ smallest positive by N2. M irreducible: all smaller generators residue≤8k, total k≤Q/8 implies total residue≤Q<Δ, cannot match residue Q+1. Thus precisely minimal 19.
Reproducible finite check (not h sweep):
```js
let pc=x=>{let n=0;while(x){n++;x&=x-1}return n},g=[[8,1],[4,3],[20,3],...[1,2,3,5,6,7,18,22,33,34,35,37,38,39].map(x=>[x,5])],dp=Array(40).fill(Infinity);dp[0]=0;for(let x=1;x<40;x++)for(let [r,k] of g)if(x>=r)dp[x]=Math.min(dp[x],dp[x-r]+k);for(let x=1;x<40;x++){let k=Math.ceil(x/8);while(k<pc(x)+pc(8*k-x))k++;if(k!=dp[x])throw Error('small N1');}for(let i=0;i<g.length;i++){let [r,k]=g[i],D=Array(r+1).fill(Infinity);D[0]=0;for(let x=1;x<=r;x++)for(let j=0;j<g.length;j++)if(j!=i&&x>=g[j][0])D[x]=Math.min(D[x],D[x-g[j][0]]+g[j][1]);if(D[r]<=k)throw Error('redundant')}
```
Executed all table rows pass, 17/17 irreducible. Therefore necessary semigroup exactly G for all h≥6. For actual faithful additive code classification h≥10, all j3 missing four odd constructions supplied by separate uniform nilpotent/trace proof; two even from all-h j2 repeated coordinates; other13 source constructions (3 basic,2 j1 four repeats,4 j2 doubled f≤1,4 Prop5.24 valid all h≥4). Thus full j3 classification all h≥10 plus independently solved h7,h9; h6/8 existence gaps must not be silently promoted.


## Independent mathematical audit
Primary §5.3 N1/N2 exact: (Q−1)n must satisfy binary digit rule at exponent2h+2, n>Qρ for residueρ>0. Remark E.2 lists 19-generator form only h6–8. Confirmed target point mass (Q−1)(40Q+33+2d+4e), all complements divisible4Q², full support V implies injection, every coordinate h-dimensional. Nilpotent map rank setup: A dimension h−1, B dimension h−2, 32*(Q/4)=8Q graph spaces, per-character load 2^k/2 times32/2^(k+1)=8, exceptional load4Q on Z. Direct Walsh expansion after outer blocks yields λ exactly as stated. Checked dimension nesting, field map disjoint images, quotient fixed kernel vs varying kernel capacities, trace identity and all four arithmetic counts; +37 last B1 hyperplanes 1+4×3=13. A separate exact F2^4 quotient coverage and 5-dimensional local line incidence test confirms all three k4 residual singleton counts and local point densities:
```json
[
  {
    "n": 39,
    "hyperplanes": 15,
    "lines": 0,
    "singletons": 0,
    "negative": 0,
    "expected": 0
  },
  {
    "n": 35,
    "hyperplanes": 14,
    "lines": 1,
    "singletons": 64,
    "negative": 0,
    "expected": 64
  },
  {
    "n": 33,
    "hyperplanes": 13,
    "lines": 33,
    "singletons": 65,
    "negative": 0,
    "expected": 65
  },
  {
    "local": 39,
    "lines": 39,
    "wrong": 0
  },
  {
    "local": 35,
    "lines": 35,
    "wrong": 0
  },
  {
    "local": 33,
    "lines": 33,
    "wrong": 0
  }
]
```
No full ambient h11 word replay is claimed; the construction was verified by testing all actual outer kernels and inner dual point types. Necessary-semigroup proof verified for small residues: y=(8k−ρ)Q+ρ, lower binary digits do not carry since ρ<Q, N1 iff k≥popcount(ρ)+popcount(8k−ρ). For large residues threshold ρ>sQ equivalent to ρ≥s(Q+1) since ρ=8u+s and 8|Q; exact M+spread or smaller generator+spread decomposition meets N2. Minimality no wrap or M substitution as proved. Independent direct binary digit elimination plus Dijkstra (not same DP) exact all residues h6..13:
```json
[
  {
    "h": 6,
    "residues": 511,
    "bad": 0,
    "penalty": 26
  },
  {
    "h": 7,
    "residues": 1023,
    "bad": 0,
    "penalty": 26
  },
  {
    "h": 8,
    "residues": 2047,
    "bad": 0,
    "penalty": 26
  },
  {
    "h": 9,
    "residues": 4095,
    "bad": 0,
    "penalty": 26
  },
  {
    "h": 10,
    "residues": 8191,
    "bad": 0,
    "penalty": 26
  },
  {
    "h": 11,
    "residues": 16383,
    "bad": 0,
    "penalty": 26
  },
  {
    "h": 12,
    "residues": 32767,
    "bad": 0,
    "penalty": 26
  },
  {
    "h": 13,
    "residues": 65535,
    "bad": 0,
    "penalty": 26
  }
]
```
Together with uniform j2 classification established separately and source existing lengths, this gives full 19 base generators exactly for h≥10; h7,h9 individually already verified, h6/8 remain open actual lengths despite necessary semigroup proved. Historical priority unconfirmed; no general q/j>3 claim. 