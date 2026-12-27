# Sharp distance to commuting permutations on one or two odd cycles

**Scope:** Only equal odd lengths with one or two cycles; Mills's general upper and sufficiently many cycles equality are prior; no priority claim.

**Prior-work review (27 December 2026):** Mills 1963 assignment and odd general bound/equality m≥n−2 are credited; formulas for m=1,2 with exceptional n=7 fill the scoped few-cycle side. No matching formula found in checked primary source; historical priority unconfirmed. Primary source: https://msp.org/pjm/1963/13-1/pjm-v13-n1-p17-s.pdf.

# Exact distance-to-centralizer ratio for one or two equal odd cycles

## Scope / primary prior
Let σ consist of m disjoint n-cycles. Unnormalized Hamming D, defect δ(τ)=D(στ,τσ), centralizer distance c(τ)=min_{λ∈C(σ)}D(τ,λ), ratio R(n,m)=max_{δ>0}c/δ. Gorenstein–Sandler–Mills 1962 https://msp.org/pjm/1962/12-3/pjm-v12-n3-p12-p.pdf proves R=n/4 for even n,m≥2 and bounds for odd. Critical prior Mills 1963 https://msp.org/pjm/1963/13-1/pjm-v13-n1-p17-s.pdf, Theorem and Lemma2: odd n≥3, upper (n−1)^2/(4n−6) all m, equality if m≥n−2. Our initial two-chain construction and run-profile upper were independent rediscoveries/weaker than this 1963 result; do NOT promote as new. New scoped result fills the few-cycle side m=1,2 for every ODD n≥3:
R(n,1)=(n−ceil(n/3))/3.
R(3,2)=2/3 (known from Mills); R(7,2)=8/5; R(2h+1,2)=h/2 for h=2 or h≥4.
For m≥3<n−2 not solved. Search specific terms for small m literature, AIRR.science and EvidencePress did not find these formulas; no priority claim. Moreno–Rivera 2016 https://link.springer.com/article/10.1186/s40064-016-3638-7 studies counts of k-commuting permutations, different problem. Arzhantseva–Păunescu 2015 allows changing both permutations; different stability question.

## Exact cycle assignment representation
Within any source cycle, defect count k partitions into k consecutive commutation runs (if k=0 clean full cycle). Each run maps by σ-step +1 into one target cycle and has constant phase shift. For a source mapped entirely into a single target, one or two breaks impossible: k1 would have full run, k2 images of two runs partition target circle, necessarily adjacent in same cyclic order, giving no break. In general equal-length cycles exclude k1; k2 necessarily one run into each of two distinct targets. A centralizing λ bijects source cycles with target cycles and chooses a rotation shift per source. Thus best agreement = maximum assignment sum of b_ij=max number of points of source i mapped by τ to target j with a common phase. This is Mills's assignment representation, not new.

## Singleton
If m1 and δ>0, k≥3, rotation agreement≥ceil(n/k), so c/δ≤(n−ceil(n/k))/k. k3 is desired. For k≥4 this is ≤3n/16; for odd n≥7, 3n/16≤(2n−2)/9≤(n−ceil(n/3))/3, as 5n≥32. n3 has only k3; n5 k4,5 bound respectively3/4,4/5≤1. Attainment: divide the cycle into three consecutive nonempty blocks A,B,C with sizes differing by at most1. Map source block order A,B,C to target order A,C,B (within each block preserving +1 orientation). Exactly three breaks (distinct cyclic adjacency), three distinct phases 0, |C|, −|B| modulo n since positive |B|+|C|<n. Max agreement largest block=ceil(n/3), ratio attained.

## Two cycles
Write n=2h+1. If h1, Mills gives exact 2/3 (transposition inside one cycle). Assume h≥2. Relabel target cycles for assignment bookkeeping so cross masses equal a≤h (they equal by bijection and can swap column labels), diagonal b=n−a≥h+1. This relabel does not alter defects or optimal agreement because corresponding centralizing swap is an isometry. If a=0, each source maps entirely to one target; clean cycles no loss, damaged k≥3 as above, c_i≤n−ceil(n/k). For k3, this ≤3h/2 for h2,3 by direct integer and h≥4 by n−n/3=4h/3+2/3≤3h/2. k≥4: loss≤n−1=2h≤hk/2. Sum yields ratio≤h/2.

For a>0, both source cycles damaged, with run counts k1,k2≥2. Each row splits runs between targets, at least one each. For a row with k runs, diagonal max phase agreement≥ceil(b/(k−1)), cross similarly ≥ceil(a/(k−1)). If k2, weights exactly b,a. Optimal agreement is max(diagonal sum,cross sum), and loss=2n−agreement.
- (2,2): agreement≥2b ⇒ loss≤2a≤2h=h(k1+k2)/2.
- (2,3): if 3-run row has one diagonal run, agreement≥2b sufficient. Else two diagonal runs, one cross run; agreement≥b+ceil(b/2) and ≥2a. If b≥h+2, first ensures loss≤5h/2. If b=h+1 and h even, first also enough. If b=h+1 and h odd, then a=h and cross≥2h, giving loss≤2h+2≤5h/2 for h≥4. Only h3 remains, loss≤8, defect5 hence 8/5.
- (2,k≥4): agreement≥b+1≥h+2 ⇒ loss≤3h≤h(k+2)/2.
- (3,3): agreement≥2ceil(b/2)≥h+2 except possible b=h+1 even (h odd). If either row has one diagonal run, sum≥b+ceil(b/2)≥h+2. Otherwise both have one cross run of mass a=h, giving agreement≥2h≥h+2. Thus loss≤3h.
- (3,4): agreement≥ceil(b/2)+ceil(b/3)≥h/2+2 (h2,3 directly; h≥4 from 5(h+1)/6≥h/2+2). Loss≤7h/2.
- k1+k2≥8: both positive diagonal weights≥1, agreement≥2 ⇒ loss≤4h≤h(k1+k2)/2.
All cases proved, including if one source k≥5 and other k3+, falls last.
Attainment h/2: swap first h points of the two cycles and fix remaining h+1 points, so 4 defects; assignment agrees at most 2(h+1) under diagonal identity, cross at most2h, distance2h. For n7 exceptional, cycles indexed [0..6],[7..13], τ one-line [0,1,2,3,7,8,9,12,13,10,11,4,5,6]. Source0 runs 4 diagonal,3 cross; source1 runs 2 diagonal phase5,2 diagonal phase1,3 cross; defect5. Diagonal agreement4+2=6, cross3+3=6, total distance14−6=8. Thus exact ratio8/5.

## Exact controls
Independent exhaustive permutation generator and phase-count assignment enumerated all τ for:
(n,m,total,noncommuting,max c/δ)
(3,1,6,3,2/3)
(5,1,120,115,3/3)
(7,1,5040,5033,4/3)
(9,1,362880,362871,6/3)
(3,2,720,702,2/3)
(5,2,3628800,3628750,3/3).
No extrapolation. Separate direct centralizer enumeration all 2*n² permutations for attaining witnesses n=7,9,11,13,21,101: (n,c,δ,#centralizer)
(7,8,5,98),(9,8,4,162),(11,10,4,242),(13,12,4,338),(21,20,4,882),(101,100,4,20402).
Pure V8 exact runs. Reproduce phase assignment: for each x=i*n+t, target j=floor(τ(x)/n), phase=(τ(x)%n−t+n)%n; count histogram W[i,j,phase], b=max phase. Defect increments if τ(i*n+(t+1)%n)≠j*n+(τ(x)%n+1)%n. m1 c=n−b00; m2 c=2n−max(b00+b11,b01+b10). Generate permutations via recursion swapping t with j≥t. Direct centralizer second enumerates cycle swap yes/no and each rotation shift, computes actual pointwise mismatch.

## Freeze rediscovery and limits
Initial all-odd upper (n²−1)/(4n) from integer run squares is valid but weaker than 1963's (n−1)²/(4n−6). Our two-chain lower 2h²/(4h−1) with m=2h−1=n−2 is precisely Mills 1963 Lemma1's construction in different labeling. It is not new. The few-cycle formulas above are the only candidate advance. No implication for general mixed cycle lengths or simultaneous operator stability, no external write/contact.
