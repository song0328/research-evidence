# Uniform classification of binary additive code lengths for Δ=2^(h+2), h≥5

Original constructive proof and reproducibility evidence. Related prior work: Sascha Kurz, [Divisible additive codes](https://arxiv.org/html/2611.41770v2), Corollary 5.18, Remark E.2, and Theorem 5.13. Historical priority is not asserted. Two generators identified as open in the source are treated below; the source's other constructions and necessary conditions are credited. For even h, restriction from the source's q=4 theorem already implies existence. The new geometric proof is uniform for +17 and for +19 when h≥7.

# Infinite family: first binary j2 generator 5·2^(h+2)+17 for every h≥5
Primary Kurz arXiv:2611.41770v2 PropB.5/B.6 and Remark E.2. Source realizes h5 (B.6) and declares j2 f2 open otherwise (h6 etc; even h≥6 existing larger-subfield consequence; h7,9,11,13 our prior direct constructions). This new proof covers all h≥5, including odd h≥15, via v-dependent rank graph families; not same maximal linear-test architecture and does not contradict its h15 obstruction. Second length5Δ+19 still not covered here. No unqualified firstness or global j2 classification. 

Set Q=2^h, Δ=4Q, V=S_(2h+2), H=S_(2h−2), E=S_(h+2), B=S_(h+1), D=S_(2h−1). Define c=h−2, m=h−1. Desired point type χ_V+Qχ_E+2Qχ_B+16χ_D. Its point mass is (Q−1)(20Q+17); every hyperplane-complement count divisible2^(2h+1), hence h-space partition gives Δ-divisible faithful additive code by source Lemma4.2. P=E⊥≤T=B⊥≤H*, dim P=c−2=h−4, dim T=c−1=h−3. H* dim2c+2. We explicitly partition outer layers into h-spaces and remaining inner H via dual c-spaces.

## Outer V layer (known graph variation)
H=A_V⊕GF(2^(h+2)), dim A_V=h−4, with A_V* exceptional precisely P. Choose full rank φ:A_V→field, ψ:outer4→field injective, independent images. For each field scalar s form h-space graph over A_V⊕outer4 of s(φ(a)+ψ(q)). At q≠0, φ(a)+ψ(q)≠0, and evaluation in s bijective: 4Q blocks cover V\H exactly once. Actual kernels L_s on H have dimension h−4. In dual formula load of each L_s⊥ is2^(h−4)/Q=1/16. For v≠0 (field character) equation u=φ*(s·v) has 2^((h+2)−(h−4))=64 solutions, gives4; v0 nonzero u gives0. Thus cV=4χ_(H*\P) on nonzero points, independent all h.

## Nilpotent D-layer family, genuinely v-dependent rank
Split H=A⊕B0, both dim m=h−1. Further A=A0⊕A2, B0=B1⊕B2 with A0,B1 field F_(2^(m−2)), dim h−3≥2, and A2,B2 dim2. Identify dual T=B1* inside H*. Let π:field→B2 be any rank2 linear projection. For a=(a0,a2), s=(s1,s2) in B0 define N_a(s)=(0,π(a0*s1)). This is F2-bilinear; every N_a is nilpotent square zero, since image in B2 and vanishes on B2. Let t run over ALL sixteen linear maps A2→B2. For each s∈B0 form h-space graph over A⊕outer one-bit q of f_t(a,q)=t(a2)+N_a(s)+q s. For fixed q=1 and each a, s↦(I+N_a)s+t(a2) bijective since (I+N_a)^2=I. Thus each family of Q/2 blocks covers D\H exactly once; sixteen families total8Q blocks cover D\H sixteen times. Kernels L_(t,s) on H have dimension m=h−1, dual incidence coefficient 2^m/Q=1/2.
For a dual character (u,v)=(u0,u2,v1,v2) with v2≠0, the equation u0(a0)=v2·π(a0*s1) determines exactly one s1 (nondegenerate field trace pairing with nonzero linear functional), s2 arbitrary four choices; additionally u2=t* v2. Thus load per t=2 iff u2=t* v2. For fixed v2≠0, all sixteen maps t give each u2 exactly4 times. Total8 on the complement of H0={v2=0} (dim2c). If v2=0, N term and t term vanish under v; equation u=0 necessary, then all Q/2 s satisfy: load Q/4 per family. For nonzero chars these are exactly T points (v1≠0), total16·Q/4=4Q. All other chars have load0. Therefore cD=8(χ_H*−χ_H0)+4Qχ_T. No fixed linear tests or fixed-rank assumption; rank is m−2 or0 depending on actual character. Exact nilpotent property holds for every h≥5.

## Dual inner partition
After all12Q outer blocks, residual length8Q+17. Primal residual M=17χ_H+Qχ_E+2Qχ_B−Σ outer χ_L. For nonzero chars, dual c-space multiset point multiplicity is (hat M+(8Q+17))/Q; expanding χ-subspace Walsh identity gives λ=17χ_H*+4Qχ_P+4Qχ_T−cV−cD, hence exactly
λ=5χ_H*+8χ_H0+(4Q+4)χ_P.
Here P⊂T⊂H0, dim H0=2c. Partition this into c-dimensional spaces explicitly:
1. Four graph units partitioning H*\H0 through fixed vertex P of dimension c−2. In quotient H0/P dim c+2=h use field F_(2^h), outer2 dims, all Q scalar graphs. Each unit contributes χ_H*−χ_H0+Qχ_P. Four consumes4χ_H*−4χ_H0+4Qχ_P. Residual χ_H*+12χ_H0+4χ_P.
2. One varying-kernel graph unit H*\H0: split H0=A'_(c−2)⊕B'_(c+2), B' field F_(2^h), choose P⊂B' (possible). Full rank Φ:A'→B', Ψ:outer2→B' independent. Each scalar s gives c-space graph over A'⊕outer2 of s(Φ(a)+Ψ(q)). Outside H0 covered once as above; in H0, every point with a≠0 covered once (scalar bijective), and a0 only yields zero. Thus inner kernel point population χ_H0−χ_B'. Entire unit contributes χ_H*−χ_B'. Residual12χ_H0+χ_B'+4χ_P.
3. Twelve copies of a Desarguesian c-spread of H0 dim2c cover12χ_H0. The remaining χ_B'+4χ_P is precisely five preimages of 2-spread lines in B'/P (dim4), each c-space containing P, cover outside P once and P five times.
Count dual spaces 4Q+Q+12(2^c+1)+5=8Q+17. Their annihilators in H are h-spaces. Thus exact residual M, complete point type. Total length12Q+8Q+17=20Q+17=5Δ+17, every coordinate rank h and spanning V. This is a complete algebraic proof for all h≥5, no finite sweep.

## Verification plan and boundaries
Independent actual dual/primal kernel counts for h5, h7, h9, h15 sought, plus proof check all parameter dimensions. At h5, c=3,m=4,B1 dim2, P dim1,T dim2, B' dim5, every construction still valid. Odd h≥15 not accessible by previous maximal-rank binary tests, now explicitly uses rank0/m−2 variation. Even h scalar prior existence not new, but uniform constructive method independent of subfield. This theorem alone leaves second generator open and does not classify j2 for every h. 

## Independent executed controls
Actual generation of every dual c-space and every outer h-space and actual kernel point populations, with independent FWHT conversion of dual point loads to primal residual (for all physical H nonzero points), passed h5,7,9,11. For h≤9 also enumerated all actual primal block points over ambient V, compared exact point type and all Walsh weights. h5: base384,dual273,n657,kernel mass3968, full point mass20367, histogram {0:1,128:7,384:24,512:32,640:4032}; h7 base1536,dual1041,n2577,kernel mass68096, full mass327279, hist {0:1,512:7,1536:120,2048:128,2560:65280}; h9 base6144,dual4113,n10257,kernel mass1107968, full mass5241327, hist {0:1,2048:7,6144:504,8192:512,10240:1047552}; h11 base24576,dual16401,n40977,kernel mass17801216, exact ambient H interface only. All badDualRank,dualMismatch,badRank,primalMismatch, and full point/weight errors where computed =0. These are new nilpotent architecture checks, not replay of previous h7/h9 codes. Independent generator physical coordinate order: A bits0..m−1, B2 bits m,m+1, B1 high h−3 bits; T=B1 basis, P=T except first bit. Outer V-family A_V=P basis, GF(2^(h+2)) low bits, graph scalar s; D-family A0 low h−3 bits, A2 last2 A bits, field s1 over B1, s2 B2. Basis a0_i + projection_low2(s1*2^i) in B2, A2 basis plus t column in B2, outer bit nH plus s1 embedded B1 and s2 embedded B2. Dual H0 basis A followed by B1; ordinary through P use H0/P remaining basis as field. Varying dual unit A' first c−2 H0 basis, B' rest (contains P). Use 12 spread copies splitting H0 into halves c,c; final 2-spread in B'/P. All deterministic.


## Independent audit (2026-12-24, 15:38 KST)
Checked primary arXiv:2611.41770v2 Remark E.2 and Introduction open question: the f=2 j=2 family is listed open beyond stated exceptions; even-h larger-subfield implication credited, no historical priority assertion. Checked all abstract dimensions and exact hyperplane complements: V 2^(2h+1); Q*E 2^(2h+1); 2Q*B 2^(2h+1); 16*D 2^(2h+2). Thus divided by 2^(h−1) each weight divisible 4Q. All coordinate restrictions h-dimensional injective, and type includes every nonzero V point, hence faithful. The nilpotent map's image is B2, it vanishes there, so I+N is invertible for all a. For each nonzero v2 the trace pairing makes the map s1→u0 bijective; independent s2 and t* v2 multiplicities give 8. For v2=0, only u=0 contributes, giving exactly 4Q on T. Checked dual inversion: for nonzero character y each h-subspace has nonzero-point Walsh value Q−1 on its annihilator, −1 otherwise, so λ=(hat M+n_inner)/Q. The four fixed graph units, one varying graph unit, twelve spreads and five 2-spread lifts have point load exactly λ, and the total number is 8Q+17. No h cutoff remains. A separate direct bit-coordinate implementation generated all outer primal blocks and all dual c-spaces, and calculated primal annihilators by direct dot-product enumeration, not inverse Walsh. All original point masses and all ambient codeword weights then checked independently:
```json
[
  {
    "h": 5,
    "blocks": 657,
    "bad": 0,
    "mismatch": 0,
    "badw": 0,
    "hist": {
      "0": 1,
      "128": 7,
      "384": 24,
      "512": 32,
      "640": 4032
    }
  },
  {
    "h": 7,
    "blocks": 2577,
    "bad": 0,
    "mismatch": 0,
    "badw": 0,
    "hist": {
      "0": 1,
      "512": 7,
      "1536": 120,
      "2048": 128,
      "2560": 65280
    }
  }
]
```
This is a proof for all h≥5 of existence of length 5·2^(h+2)+17, not length 5·2^(h+2)+19 or complete general family. Historical priority unconfirmed. 


# Infinite family: second missing binary j2 generator 5·2^(h+2)+19 for every h≥5
Primary Kurz arXiv:2611.41770v2 PropB.5/B.6, Cor5.18, Remark E.2. For h5 source B.6, even h≥6 scalar restriction from Theorem5.13 q4,m=h/2 (also in Theorem5.14) (h6 etc). Here explicit uniform algebraic construction for every h≥7, including odd h≥15, extending nilpotent first family and new trace-family inner partition. Together with first missing generator (separate note) and source other generators, gives full binary j2 length classification for all h≥5. No general j3 claim, no firstness unqualified. 

Set Q=2^h, Δ=4Q, V=S_(2h+2), H=S_(2h−2), E=S_(h+2), B=S_(h+1), F=S_(2h+1), D=S_(2h−1). c=h−2, m=h−1. Target point type χV+2χF+QχE+16χD, total mass (Q−1)(20Q+19), point divisibility2^(2h+1), yields faithful Δ-divisible code if h-partitionable. P=E⊥≤T=B⊥≤H*, dim P=c−2=h−4, dim T=c−1=h−3.

## Outer spaces and nilpotent change
First remove two copies ordinary lifted graph partition F\B (field B dim h+1, outer h) =4Q h-spaces, leaves2χ_B. V\H varying-kernel graph family same as first generator (A_V dim h−4, field dim h+2, φ full rank, ψ outer4 independent, P exceptional) =4Q spaces, cV=4(χ_H*−χ_P). D\H: H=A⊕B0 each dim m, split A=A0⊕A3, B0=B1⊕B3, A0=B1 field GF(2^(h−4)) (dim≥3 for h≥7), A3,B3 dim3. Identify B1*=P. Fix rank3 projection π:field→B3. Let t range over eight field scalar maps A3→B3 in GF8, each twice (16 total). For each s=(s1,s3) in B0, graph over A⊕outer one-bit q of t(a3)+N_a(s)+q s, N_a(s)=(0,π(a0*s1)). N_a²=0. For q1, s→(I+N_a)s+t(a3) bijective, so each family Q/2 spaces covers D\H exactly once, 16 families8Q spaces.
For dual character (u0,u3,v1,v3) with v3≠0, field evaluation s1→u0 bijective (nonzero functional composed with field multiplication); s3 arbitrary eight choices. Coefficient each kernel incidence 2^m/Q=1/2, load per family4 iff u3=t* v3. All eight GF8 scalar maps give every u3 once, repeated twice => total8. If v3=0, requires u=0 and all s, each load Q/4, total4Q on P, zero on all other nonzero chars. Thus cD=8(χ_H*−χ_H0)+4Qχ_P, H0={v3=0} dim2c−1, choose T inside H0 containing P. No fixed rank assumption.
Total outer16Q spaces, residual4Q+19. Primal M=17χH+QχE+2χB−Σ V,D kernels. In dual formula (hat M+(4Q+19))/Q, expand subspace Walsh; λ=15χ_H*+4QχP+4χT−cV−cD =3χ_H*+8χ_H0+4χP+4χT. Need c-space partition.

## Inner uniform trace-family partition
Split H0=A'_(c−3)⊕B'_(c+2) with T≤B'. H*/H0 outer3. For one graph unit, field B' of size Q, φ:A'→B' full rank c−3, ψ:outer3→B' injective disjoint images. Graph over A'⊕outer3 for all scalars gives Q c-spaces, covers outside H0 once, inside kernel population χ_H0−χ_B'. Thus contributes χ_H*−χ_B'. Three copies leave 8χ_H0+3χ_B'+4χP+4χT.
Now H0=T⊕Y, dim T=c−1, Y=c. Identify T with trace-zero subspace of GF(2^c), Y with full GF(2^c). Fix θ of absolute trace1. For every nonzero a in field define
X_a={(x,a x+ε a θ): Tr(x)=0, ε∈F2} ≤ H0.
It is c-dimensional because aθ≠0. For x≠0 trace0, x and x+θ both nonzero; for any y≠0, each equation y=a x or y=a(x+θ) has exactly one nonzero a, distinct. y0 never. At x0,y≠0, exactly one a gives y=aθ. Thus Σ_(a≠0) χ_Xa=2χ_H0−2χ_T−χ_Y. Four copies consume8χ_H0−8χ_T−4χ_Y. Remaining4χ_Y+3χ_B'+4χP+12χT. Remove4 copies Y, leaving3χ_B'+4χP+12χT.
Inside B' dimc+2, partition remaining into19 c-spaces by dual lines. For nonzero z, (hat M+19)/2^c=χ_(P⊥)+6χ_(T⊥) since constant−3−4−12+19=0. P⊥ dim4, T⊥ dim3 nested. Take a 2-spread of P⊥ (5 lines), plus twice all seven Fano lines in T⊥ (each point covered6). Their 19 annihilators partition exactly. Total dual c-space count3Q +4(2^c−1)+4+19 =4Q+19. Append annihilators in H (h-spaces), exact point type. Thus length20Q+19, all h≥7.

## Global fixed-family implication
Source Cor5.18 j2 h≥5 gives necessary semigroup minimal generators: Δ, Δ+4, 2^(2h)+2^h+1, 3Δ+2,3Δ+10, and5Δ+c+2d+8f with c=1,d∈{0,1},f∈{0,1,2}. Source realizes three general by spreads, 3Δ+2/+10 by repeated j1 Theorem5.14, 5Δ+1/+3 via Cor5.21(a), +9/+11 via Cor5.21(b), h5 f2 by PropB.6. The missing +17/+19 now supplied by both uniform proofs (h6 f2 via q4 theorem prior; +17 also direct allh, +19 h≥7 direct). Thus all positive integer combinations exactly all faithful binary Δ-divisible additive code lengths for every h≥5, based on source N1/N2 necessary conditions; no general j3 claim. Existing even h≥6 scalar restriction credited, odd h≥15 new exact methods extend former bounded constructions. Full proof of both families independent of brute enumeration. Executed verification outputs pending append.

## Independent actual constructions and checks
h7: θ1, trace-zero basis [2,4,9,16], outer [512,512,1024], dual531, n2579, kernel mass68096, all badDualRank,dualMismatch,badRank,primalMismatch0. Full actual mass327533, point mismatch0, badWeight0, histogram {0:1,512:1,1024:6,2048:120,2560:65408} (65536 words).
h9: θ1, trace-zero basis [2,4,8,16,32,64], outer [2048,2048,4096], dual2067,n10259,kernel mass1107968, all rank/load/interface errors0. Full actual mass5242349, point mismatch0,badWeight0, histogram {0:1,2048:1,4096:6,8192:504,10240:1048064} (1,048,576 words).
h11: θ1, trace-zero basis [2,4,8,16,33,64,128,256], outer [8192,8192,16384], dual8211,n40979,kernel mass17801216, all badDualRank,dualMismatch,badRank,primalMismatch0 (exact whole H interface, no full ambient enumeration claimed).
Coordinates: primal P high h−4 bits of H, T one extra next-high bit h+1; A contains low h−2 bits and T extra bit; B3 bits h−2,h−1,h; B1=P. t scalar GF8 maps basis of A3 to B3, each twice. Other graph coordinate rules same first family. Dual H0 ordered basis A followed by P; A' first c−3 H0 basis (disjoint T), B' remaining basis includes T. Y=H0 basis excluding T. Trace-zero basis via elimination of actual GF(2^c) elements with trace0, align to T basis in listed order. Fano/2-spread line construction exact in B' coordinate annihilator. This is independent new geometry check, not repeated prior h7/h9 model. All field arithmetic masks previously verified: GF8 polynomial11, degree c 5/7/9 mask37/131/529, h7/9/11 masks131/529/2053, outer h+1 GF256/1024/4096 masks283/1033/4179, h+2 529/2053/8219. 


## Dot independent verification and full classification (15:45 KST)
Corollary 5.18 exact primary source checked: https://arxiv.org/html/2611.41770v2 (lines 848–857), Remark E.2 (2051–2055), Theorem 5.13 (779–789). For even h=2m≥6, q=4 theorem 5.13 gives 4^(m+2)+4^(m+1)+16+c =5Δ+16+c, c=1,3, Δ=4^(m+1). Restrict F4 to F2, preserving coordinate image F_(4^m)=F_(2^h) and weights; this is prior, not new existence. h5 source B.6. 
Independent analytic audit: outer F\B partition field size 2Q times two; primal residual mass and nonzero Walsh constants give λ=3χ_H*+8χ_H0+4χ_P+4χ_T. Checked 3 graph units, trace-zero X_a count and membership; trace1 θ ensures distinct nonzero x and x+θ, so exactly two distinct a for nonzero x,y, one a for x=0,y≠0 and no a for x≠0,y=0. Four copies plus four Y leave 3χ_B'+4χ_P+12χ_T. Dual 2-line multiplicity χ_(P⊥)+6χ_(T⊥) by exact Walsh transform; spread 5 plus 2×7 Fano lines gives 19. All dimensions nonnegative at h7 and thereafter. Sum 3Q+4(2^c−1)+4+19=4Q+19. Independent direct bit-coordinate implementation (all actual primal and dual blocks, each annihilator found by direct dot products, entire point type and all ambient words) at h7:
```json
{
  "h": 7,
  "n": 2579,
  "bad": 0,
  "mismatch": 0,
  "badw": 0,
  "hist": {
    "0": 1,
    "512": 1,
    "1024": 6,
    "2048": 120,
    "2560": 65408
  },
  "traceBasis": [
    2,
    4,
    9,
    16
  ],
  "theta": 1,
  "lines": 19
}
```
First implementation lacked the GF4 polynomial, detected 128 point mismatches/512 nondivisible words; corrected by explicit polynomial x²+x+1, all zero. This is a failed implementation control, not a counterexample to theorem. Independent replay below. Together with the independently audited +17 proof above, the two formerly missing families are all realized. Consequently the set of positive lengths for every h≥5, Δ=2^(h+2), is exactly the numerical semigroup generated by Δ, Δ+4, 2^(2h)+2^h+1, 3Δ+2,3Δ+10,5Δ+1,5Δ+3,5Δ+9,5Δ+11,5Δ+17,5Δ+19 (source necessary conditions and remaining generators; direct sum closes attainable lengths). No j3 claim, historical priority unconfirmed. 

```js
function second(h){const poly={2:7,3:11,5:37,7:131,8:283,9:529};const Q=1<<h,c=h-2,m=h-1,H=2*h-2,V=H+4,ps=new Int32Array(1<<V)
function mul(a,b,d){let z=0;while(b){if(b&1)z^=a;b>>=1;a<<=1;if(a&(1<<d))a^=poly[d]}return z}
function tr(a,d){let z=a;for(let i=1;i<d;i++){a=mul(a,a,d);z^=a}return z}
function p(x){x^=x>>>16;x^=x>>>8;x^=x>>>4;return (0x6996>>>(x&15))&1}
function sp(b){let r=[0];for(let x of b)r=r.concat(r.map(y=>x^y));return r}
function emb(b,x){let z=0;for(let i=0;i<b.length;i++)if(x>>i&1)z^=b[i];return z}
let n=0,bad=0;function add(b){let a=sp(b);if(a.length!==Q||new Set(a).size!==Q)bad++;for(let x of a.slice(1))ps[x]++;n++}
function dual(b){if(new Set(sp(b)).size!==1<<c)bad++;let k=0;for(let x=1;x<1<<H;x++)if(b.every(y=>!p(x&y))){ps[x]++;k++}if(k!==Q-1)bad++;n++}
let HB=Array.from({length:H},(_,i)=>1<<i),P=HB.slice(H-(c-2)),T=HB.slice(H-(c-1)),B=HB.filter(x=>!T.includes(x)),O=[...T,1<<H,1<<(H+1),1<<(H+2)];
for(let r=0;r<2;r++)for(let s=0;s<2*Q;s++)add(O.map((x,i)=>x^emb(B,mul(s,1<<i,h+1))))
let VF=HB.filter(x=>!P.includes(x)),Vout=Array.from({length:4},(_,i)=>1<<(H+i));for(let s=0;s<4*Q;s++)add([...P,...Vout].map((x,i)=>x^emb(VF,mul(s,1<<i,h+2))))
let B3=HB.slice(h-2,h+1),A=HB.filter(x=>!P.includes(x)&&!B3.includes(x)),A0=A.slice(0,h-4),A3=A.slice(h-4);for(let r=0;r<2;r++)for(let t=0;t<8;t++)for(let s=0;s<Q/2;s++){let a=s>>3,b=s&7;add([...A0.map((x,i)=>x^emb(B3,mul(a,1<<i,h-4)&7)),...A3.map((x,i)=>x^emb(B3,mul(t,1<<i,3))),(1<<H)^emb(P,a)^emb(B3,b)])}
let H0=HB.filter(x=>!B3.includes(x)),AA=H0.filter(x=>!T.includes(x)).slice(0,c-3),BB=H0.filter(x=>!AA.includes(x));for(let r=0;r<3;r++)for(let s=0;s<Q;s++)dual([...AA,...B3].map((x,i)=>x^emb(BB,mul(s,1<<i,h))))
let Y=H0.filter(x=>!T.includes(x)),TB=[],set=new Set([0]);for(let x=1;x<1<<c;x++)if(!tr(x,c)&&!set.has(x)){TB.push(x);set=new Set(sp(TB))}let theta=1;while(!tr(theta,c))theta++;if(TB.length!==c-1)throw Error("trace");for(let r=0;r<4;r++){for(let a=1;a<1<<c;a++)dual([...T.map((x,i)=>x^emb(Y,mul(a,TB[i],c))),emb(Y,mul(a,theta,c))]);dual(Y)}
let Pd=BB.map((x,i)=>P.includes(x)?0:1<<i).filter(Boolean),Td=BB.map((x,i)=>T.includes(x)?0:1<<i).filter(Boolean);let L=[];for(let a=0;a<4;a++)L.push([Pd[0]^emb(Pd.slice(2),mul(a,1,2)),Pd[1]^emb(Pd.slice(2),mul(a,2,2))]);L.push(Pd.slice(2))
let seen=new Set;for(let a=1;a<8;a++)for(let b=a+1;b<8;b++){let key=[a,b,a^b].sort((a,b)=>a-b).join(",");if(!seen.has(key)){seen.add(key);let z=[emb(Td,a),emb(Td,b)];L.push(z,z)}}
for(let l of L){let bs=[],ss=new Set([0]);for(let x=1;x<1<<BB.length;x++)if(l.every(y=>!p(x&y))&&!ss.has(x)){bs.push(x);ss=new Set(sp(bs))}dual(bs.map(x=>emb(BB,x)))}
let mismatch=0;let emask=((1<<H)-1)^P.reduce((a,b)=>a|b,0);for(let x=1;x<ps.length;x++){let expected=1+(x<1<<(H+3)?2:0)+((x&~emask)===0?Q:0)+(x<1<<(H+1)?16:0);if(ps[x]!==expected)mismatch++}let z=Array.from(ps);for(let k=1;k<z.length;k*=2)for(let i=0;i<z.length;i+=2*k)for(let j=0;j<k;j++){let a=z[i+j],b=z[i+j+k];z[i+j]=a+b;z[i+j+k]=a-b}let hist={},badw=0;for(let a of z){let w=(z[0]-a)/Q;hist[w]=(hist[w]??0)+1;if(w%(4*Q))badw++}return{h,n,bad,mismatch,badw,hist,traceBasis:TB,theta,lines:L.length}}
console.log(second(7));
```
