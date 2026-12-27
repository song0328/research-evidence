# Nearly all cancelling labels can be required in a weakened dot-algebra expression
## Scope and antecedent
This is a quantitative extension of Hermann Wilhelm's [Refutation of the Non-Cancelling Intersections Conjecture](https://arxiv.org/html/2608.27416v2), especially §§2, 4–7 and §9(2). The refutation itself is due to prior work (the note credits an independent argument by Alexander Walz). This proof concerns the follow-up question about how many zero-Möbius vertices must occur when such vertices are allowed. It does not give an explicit smallest counterexample or establish historical priority.

## Claim
For each prime p≥10^8 let r=⌊p^(1/4)⌋ and L=p(p+1). A marking of the affine plane can be chosen such that, in the associated Wilhelm plane lattice (the construction P_{p,m} in the cited paper), any weakened winning dot-algebra tree or monochromatic principal-downset toggle sequence uses more than (1−24/r)L distinct zero-Möbius labels. Each of these labels occurs at least twice. The lattice has exactly L cancelling labels and p^3+2p^2+2 vertices. The fraction of cancelling labels forced therefore tends to one. The quantifier is over the number of distinct labels; no individual label is proved indispensable in every expression.

## Selecting the marking
For T⊆F_p² with pr≤t=|T|≤2pr, put j_l=|T∩l| for each affine line l. Double counting incidences and ordered pairs gives ∑j_l=t(p+1) and ∑j_l²=t(t+p). Therefore under a uniform choice of line, E(j_l)=t/p and Var(j_l)=t(p²−t)/(p²(p+1))≤2r. Call a line good when 2≤j_l≤4r. Any other line differs from the mean by at least r/2, giving at most 8L/r nongood lines.

Choose independently on each line w=⌈sqrt(2p)⌉+1 marked points uniformly. For a good line the probability of hitting T is at most 4rw/p≤8/r (w≤2sqrt(p), r²≤sqrt(p)). Write H_T for the number of hit good lines. Then E[2^H_T]≤(1+8/r)^L≤exp(8L/r), hence Pr(H_T≥16L/r)≤exp((8−16ln2)L/r)<exp(−3L/r) using ln2>11/16. There are at most p^(4pr+2) choices of T in the band. The log union bound is (4pr+2)ln p−3L/r<0: use 4pr+2≤5pr, r²≤sqrt(p) and ln p≤sqrt(p)/10 for p≥10^8. Thus one marking works for the whole band. There are > (1−24/r)L good lines containing at least two points of T and no marked point of T; call them missed.

## The lattice and weakened operations
Use the plane lattice P_{p,m} of the cited paper. Here is its incidence structure for clarity. There is one top, one coatom per point, one line vertex b_l below its p points, one global bottom, and p−1 intermediate vertices for each line. These intermediate vertices have as parents distinct pairs of marked points of that line; choose p−1 pairs whose union covers all w marked points (possible since the complete graph on w points has at least p−1 edges, and first choosing a covering set takes at most ⌈w/2⌉). Each intermediate vertex is above the associated line vertex. All other comparabilities are the transitive closure. The uniqueness of an affine line through two points and the uniqueness of a chosen pair on its line give the lattice meet/join property. In particular this is the same construction as the source.

Let μ(top)=1 and recursively μ(v)=−∑_{u>v}μ(u). Coatoms have μ=−1, intermediate vertices μ=1, and line vertices μ=−(1−p+(p−1))=0. The bottom has μ=−(1−p²+(p−1)L), which is nonzero. Thus there are precisely L zero labels.

A weakened expression is allowed to use the principal downset S_v of any non-top label v, including those with μ(v)=0. Union nodes require disjoint inputs; subtraction nodes require the right input to be a subset of the left. A winning expression produces all non-top elements. Such expressions exist in every finite poset: inductively form a singleton by subtracting the union of its proper descendants' singletons from its principal downset. Likewise every singleton flip can be implemented by allowed monochromatic downset flips: first match all proper descendants to the color of the vertex by induction, flip the entire downset, then restore those descendants using their singleton flips. This justifies the weakened optimization.

At a tree node consider only the point coatoms present. Each leaf has at most one such point. A union node's larger child has at least half its point count; at a subtraction node the left child has at least its count. Starting from p² points and descending by those choices, the last node with ≥pr points has fewer than 2pr points (indeed ≤2pr−2). In a winning toggle sequence an intermediate state has exactly pr points since a move changes at most one point coatom.

## Counting labels in that intermediate state
Let δ_X(v) count, with signs, occurrences of each label in a subtree with state X. At a subtraction the right counts receive a minus sign; at a union the counts add. Linearity of indicators for the legal operations proves
```
1[a∈X] = ∑_{v≥a} δ_X(v).
```
For toggle prefixes take + signs for additions, − for removals; the same formula telescopes. In both cases δ_X(top)=0, and uniqueness follows descending the poset.

Use a medium state X from the previous paragraph, with T its points. For a missed line l the marked parents of all its intermediate vertices are absent. Their signed coefficients therefore equal their own indicators. Each point coefficient is its own indicator as well. Evaluating the identity at b_l gives
```
δ_X(b_l)=1[b_l∈X]−|T∩l|−#{intermediate vertices of l in X}≤−1.
```
Every missed line has its own distinct zero-labelled occurrence. At the winning root/terminal state, the coefficients are −μ(v) for v≠top by descending uniqueness; thus each b_l has net count zero. A nonzero subtree signed count has a uniform sign when inherited up to the root, so it requires cancellation by at least one occurrence outside that subtree. For a sequence the negative prefix count is canceled later. Consequently each forced distinct line label occurs at least twice.

## Order growth
Within this plane family the number of distinct forced zero labels is Ω(N^(2/3)) for N=p³+2p²+2. To get an extremal linear lower bound over all finite lattices, fix one large prime and its marking and take k horizontal copies with common top and bottom. Distinct copies have no other cross-comparabilities. The point projection in each copy still yields its own medium node/state and the line calculation applies separately. This forces >k(1−24/r)L different labels in a lattice with 2+k(N−2) vertices. A short chain below the common bottom can pad to each larger order without changing those upper intervals. With trivial upper bound n−1 on distinct non-top labels, the maximum of the minimum count is Θ(n). This last statement is only an extremal growth-order result; it does not assert that all labels in every lattice are necessary.

## Independent finite controls
The original verifier replay was independently rerun: full meet/join checks for planes p=5,7,11 of orders 177,443,1575; 17,440 local formula checks, 4,597 missed-line states, 1,466 forced negative coefficients, three negative controls and 600 exact incidence/variance controls. Legal weakened expressions and toggle sequences were replayed in the p=7 and p=11 examples, together with a marked-pair subtraction control that produces no negative line coefficient. These small controls verify the exact mechanics; they are not a large-plane marking or a computational proof of asymptotic existence. The existence is the preceding analytic argument. No peer-review or worldwide-firstness claim.
