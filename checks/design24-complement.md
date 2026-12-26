# Simple 4-(24,12,30) Designs: Complementary Blocks Ruled Out

## Result
For a hypothetical simple 4-(24,12,30) design, every block has at least 192 odd neighbours and incidence rank is at least 18; no two blocks can be complementary.

## Source and scope
Primary/relevant source: https://arxiv.org/html/2612.00648v1

Existence of the design and priority remain unresolved. This is a scoped research result; historical priority has not been established. Not peer reviewed.

## Proof and reproducible evidence
Let D be hypothetical simple 4-(24,12,30) design. Derived indices lambda_i for i=0..4 are (644,322,154,70,30). For any fixed subset X size w and n_j blocks B with |B intersect X|=j, moment identity sum_j binom(j,i)n_j=binom(w,i)lambda_i follows by counting each i-subset of X. For w=12 and X a block, n12=1 by simplicity and n0=0 or1 since V\X unique complement.

**Theorem 1 (no complementary blocks and local odd-neighbor lower).** Every block B has exactly zero disjoint blocks, i.e. its complement cannot be a block. Moreover at least192 blocks have odd intersection with B, a sharp bound for local integer intersection moment system (not actual existence).

Hand proof using centered degree-four polynomial:
p(j)=−(j−6)^2((j−6)^2−4)/3.
Binomial-basis coefficients are (−384,209,−98,36,−8), so sum p(j)n_j=−192 at w=12. Its values j0..12 are (−384,−175,−64,−15,0,1,0,1,0,−15,−64,−175,−384).
Define a=n1+n11, b=n3+n9, c=n5+n7, q=n2+n10, r=n4+n8, h=a+b+c (# odd intersections). Summing p with n12=1 yields
h=192+384*n0+176*a+16*b+64*q.
All RHS terms nonnegative, h>=192. If n0=1, h>=576 and h<=642 because n0=n12=1. Thus a=0 (176>66), b<=4 and q<=1. Centered second moment p2=(j−6)^2 has coefficients (36,−11,2) and exact sum1008. Under n0=1, this is 72+h+24a+8b+16q+4r. Since r<=642−h−q and a=0, b<=4, q<=1, h>=576, sum <=72+32+4*642−3*576+12=956, contradiction. Therefore n0=0 always. Stronger than exclusion of complement-closed designs: no single complementary block pair. The local profile n0..12=(0,0,0,0,115,64,256,128,80,0,0,0,1) satisfies every integer moment, capacity and h=192 exactly; so the local lower cannot improve merely using those scalar moment conditions. No actual design asserted.

**Theorem 2 (binary dual restriction):** let C be binary span of all incidence vectors of blocks, U=C^perp. Then all weights in U belong to {0,8,16,24}. U contains all-ones because block size even; effective length24. Hence U is triply-even, known cited classification gives dim U<=6, dim C>=18. In particular no subset of a binary self-orthogonal code (including extended binary Golay dodecad code) can realize this design. This excludes every block pair being even-intersecting; theorem1 is much stronger local odd-neighbor result.

Proof: for x in U, w=wt(x), every intersection j even. The polynomial binom(j/2,4) is integer for even j and has binomial basis coeffs (0,−5/128,5/64,−3/32,1/16). Its total via moments is
−5/128*w*322 +5/64*binom(w,2)*154 −3/32*binom(w,3)*70 +1/16*binom(w,4)*30.
Exact arithmetic for w=0..24 shows it is integer iff w=0,8,16,24 (enumeration with 25 explicit rational values suffices; code checks). At w12 it is255/2. If w8, exact five-equation moment system on j0,2,4,6,8 gives (0,112,420,112,0), so every dual octad meets every block in2,4,6 only; dual weight16 complementary profile same counts on j4,6,8,10,12. This marginal is feasible, so weight8 not individually ruled out. C subset self-orthogonal code impossible since then any block would itself lie in U and weight12 prohibited. Separately, since classification max6, even any code of dimension<18 cannot contain all blocks. Explicit RM(1,4) of length16 direct sum repetition8 gives dimension6 triply-even control with enumerator 1+31z^8+31z^16+z^24, showing code classification itself cannot sharpen without design-specific extra data. Not actual design. Also exact joint moments for two distinct octads (must intersect0 or4 by triply-evenness), for disjoint octads partition into three 8-sets with resulting tuple counts 56 for each permutation of (2,4,6), 308 for (4,4,4). For overlap4, atoms sizes4,4,4,12: 21 nonnegative integral joint profiles uniquely determined, preserved checker output. These necessary distributions do not yield contradiction.

**Syndrome divisibility:** for all 24-bit x (not only dual), let w=wt(x), h=# odd intersections with design. Boolean parity polynomial 1_{j odd}=sum_{i>=1} (−1)^{i−1}2^{i−1}binom(j,i). Mod16 terms i>=5 vanish; design moments yield h≡322w−308*binom(w,2)+280*binom(w,3)−240*binom(w,4)≡2*(w mod2) (mod16). Consequently the image of the even-weight input space in length644 incidence syndrome space is 16-divisible, dimension rank(C)−1>=17 because kernel U consists of even weights. All odd-input syndromes weights ≡2 mod16, so all-ones length644 (weight4 mod16) cannot be a syndrome of any input. No classification of resulting long code claimed.

## Independent verification and limitations
Root exact polynomial, moments, all25 dual weights, odd-neighbor profile; triply-even bound from Körner–Kurz Table4 https://www.aimsciences.org/article/doi/10.3934/amc.2023050. Existence not solved.
