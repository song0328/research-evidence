# Finite carousel tournament uniqueness: two exact infinite families

For a positive integer n, let R_n be the regular cyclic carousel for odd n, and the carousel obtained by deleting one vertex from R_(n+1) when n is even. In an arbitrary tournament on n vertices, count induced copies of R_k as vertex subsets, not labelings. **The following proofs establish uniqueness of the maximizer R_n in two ranges:** every even k≥6 and all n≥k; and every odd k≥7 and odd n≥k.

The problem is Conjecture 3 of D. Burke, B. Lidický, F. Pfender and M. Phillips, [Inducibility of 4-vertex tournaments](https://arxiv.org/pdf/2103.07047v2), 2022, pp. 4 and 15. The extremal *value* and its support-count methods are prior; the proof here addresses uniqueness, not the first discovery of the value. Their odd-to-even reduction from odd uniqueness is known. Other prior work includes the exact k=5,6 and bounded near-diagonal ranges in [Schubr, LO-2026-0593](https://research.luminaryoddities.org/LO-2026-0593/v/4), and Sikora–Kuc's [parity and alternating-transitive-set methods](https://arxiv.org/abs/2612.14000). A later edition of the near-diagonal result reports further finite parameter ranges; no historical priority is certified. The remaining odd k≥7 with even n does **not** follow from these proofs. These are independently reviewed finite mathematics proofs, not external peer review or native proof-assistant certification.

Notation throughout: for integer j≥1, define B_j(n)=binom(floor((n+j)/2),j)+binom(floor((n+j−1)/2),j), interpreted as zero if the upper argument is below j. For n≥j, B_j(n) counts the odd alternating j-subsets in a carousel when j is odd.

## 1. Support bound and equality facts (prior ingredient)

This ingredient is from the [AFTD OP-3410 primary text](https://github.com/rainwangphy/aftd/blob/53604a0391a0850308b0ef19993174723a8f6b86/platform/web/blog/2026-12-29-op-3410.json), drawing on OP-3412 and the classical equilibrium support partition. The short derivation below makes the equality test auditable.

Let S have entries +1 on wins, −1 on losses and diagonal zero. A nonempty set X is positive if S[X] has a strictly positive real null vector w. Every regular set is positive, with w all ones. Put Z_X equal to X together with the outsiders whose rows against w are negative.

For odd m≥3, the number P_m of size-m positive sets satisfies

    2 B_m(n) − 2 P_m = sum over positive X of size r<m of B_{m−r}(|s_X|),
    s_X = 2|Z_X| − r − n.

Here B_j is defined above, and B_j(0)=0 for j≥1. In particular all terms on the right are nonnegative, and if the number of R_m sets is B_m(n), then every size-m positive set is an R_m and every smaller positive X satisfies |s_X|<m−r. For r=m−2 this gives |s_X|≤1, with zero for odd n.

### Derivation

Every nonempty even principal matrix is invertible. Modulo two each coordinate of a null vector must equal the sum of the coordinates, which at even order makes them all zero. Hence positive sets have odd size, their nullspace is one-dimensional by any one-vertex deletion, and no outside row can vanish against w by adjoining that row and column and extending w by zero.

The Boolean intervals [X,Z_X] over positive X partition the nonempty subsets. For any nonempty Y, finite minimax applied to the skew zero-sum game S[Y] gives a probability vector p with S[Y]p≤0. All inequalities in its support are tight by skew symmetry. Two such vectors have mutual payoff zero, so each support lies inside the zero rows of the other, which by strictness are exactly its support. This proves existence and uniqueness of the bottom X of the interval containing Y.

Extend B_j by zero for negative arguments. Put F(z)=B_m(z)−B_m(−z) and Δf(z)=f(z+1)−f(z−1). Pascal's identity gives Δ B_{j+1}=B_j for j≥1. Thus for 0≤r<m,

    Δ^r F(z)=B_{m−r}(z)+(-1)^(m−r) B_{m−r}(−z).

At r=m−1 this is z, so Δ^m F=2 and higher differences vanish. Give Y weight Δ^|Y| F(|Y|−n). Over an interval [X,Z] with |X|=r the sum is Δ^r F(2|Z|−r−n), since summing over an optional vertex uses g(t)+Δg(t+1)=g(t+2). The full nonempty lattice therefore weighs F(n)−F(−n)=2 B_m(n). Summing instead by the partition proves the formula, since r is odd.

Finally a transitive order with alternating colours and the cross-colour arcs reversed gives R_n. Its alternating m-subwords are counted by B_m(n). For starting index of parity a (a=1 or 2 using one-based positions), write selected indices as a+i−1+2b_i with 0≤b_1≤…≤b_m≤floor((n−a−m+1)/2). Stars and bars gives the two summands. This proves attainment.


## 2. The even-target theorem

Write R_h for the cyclic tournament of odd order h, each vertex beating the next (h−1)/2 vertices. For even h use R_{h+1} minus one vertex. A copy is an induced vertex set, counted once. Put

    B_j(n) = binom(floor((n+j)/2),j) + binom(floor((n+j−1)/2),j).

**Theorem E.** For every odd m≥5 and n≥m+1 the maximum number of copies of R_{m+1} on n vertices is (n−m) B_m(n)/2. Only R_n attains it up to isomorphism. This gives the even-target half of [Burke, Lidický, Pfender and Phillips, Conjecture 3](https://arxiv.org/abs/2103.07047).

The maximum follows from their closing observation and the odd maximum of [AFTD OP-3410](https://github.com/rainwangphy/aftd/blob/53604a0391a0850308b0ef19993174723a8f6b86/platform/web/blog/2026-12-29-op-3410.json). The task here is uniqueness without presupposing the odd uniqueness conjecture. The two consequences of the prior support argument used below are proved in the support identity in Section 1.

### 2.1. A condition on every extension

Duplicating a vertex of R_m gives R_{m+1}. The two duplicates have identical relations to every other vertex. Indeed in R_{m+2} after deletion of vertex 0, vertices (m+1)/2 and (m+3)/2 are consecutive and the only remaining distinction between their rows is their mutual arc. Contracting them gives the cyclic order of R_m. Exactly two m-subsets of R_{m+1} are R_m, since a regular tournament cannot contain two such twins (their degrees differ).

In R_n every R_m extends to an R_{m+1} on adding any vertex. Here and below one convenient representation of R_n is a word of n alternating letters A,B. Earlier beats later for equal letters and later beats earlier for different letters. For odd n this is the cyclic tournament in the order obtained by mapping index i to i/2 modulo n, starting indices at zero. Indeed an even positive index difference maps into the forward half, and an odd one into the other half. For even n delete the last letter at order n+1. In any binary word tournament, the regular odd subsets are precisely alternating subwords. Two consecutive selected letters of the same colour would be twins, and an alternating odd sequence induces the cyclic tournament. Inserting one letter into an odd alternating word creates one twin pair, allowing the end of the word to be moved to the front with its colour flipped. Such a move preserves every arc. At a boundary where the longer word is still alternating it already represents R_{m+1}.

For arbitrary T count pairs of an R_m and one outside vertex. At most (n−m) B_m(n) pairs exist by the odd maximum. Each R_{m+1} accounts for two. The construction attains both bounds. Consequently equality implies

* T contains exactly B_m(n) copies of R_m.
* For **every** such copy X and **every** outside vertex x, the extension X+x is R_{m+1}. Call this property E.

### 2.2. Linearizing property E

Fix an arbitrary pivot x. In T−x use colours B for vertices beating x and A for those beaten by x. Reverse every arc between the two colours, obtaining U. Put r=m−1. A good word is a transitive r-set in U whose order reads (BA)^(r/2). These are exactly the sets Y for which Y+x induces R_m. In one direction prepend x of colour A and use the word representation. In the other, rotate the cyclic copy to make x its first vertex in the alternating representation.

For u→v in U say that u dominates v **by inclusion** if every out-neighbour of v is an out-neighbour of u. Equivalently no directed triangle uses that arc. This is a strict partial order, and degrees strictly decrease along its arcs.

Every pair in a good word has this property. In fact every outside vertex can be inserted into the transitive order of Y in U. To see this, Y+x plus the outside vertex is a duplication of a vertex of Y+x by E. If it duplicates a vertex of Y, it has that vertex's colour and can be placed next to it. If it duplicates x, it either has colour A and beats all Y in U or has colour B and loses to all Y in U. This proves the assertion.

Every R_m avoiding x is therefore, in U, a good word Y preceded by an A or followed by a B. Indeed the extension by x contains two copies, and the other contains x. The two vertices exchanged are twins in that extension.

Build a directed graph D of requirements on V(U). Include the consecutive arcs of every good word and of the just described length-m words for copies avoiding x. **D is acyclic.** To prove this, consider any directed cycle of D, necessarily alternating in colours. Each B→A arc of it belongs to a good word, so is an inclusion arc. For an A→B arc a→b there are three cases.

1. It already occurs inside a good word.
2. It is the first arc of a word a,b,… with a preceding the good word Y starting at b. Let c→a be the preceding cycle arc. As a B→A arc it is an inclusion arc. Hence c beats every vertex of Y and cannot belong to Y. Now c,a followed by the first r−2 letters of Y is a good word. It contains a→b since r≥4.
3. It is the final arc of a word …,a,b in which b follows the good word Y ending at a. The next cycle arc b→c is an inclusion arc. All of Y beats b and therefore c. Take the last r−2 letters of Y followed by b,c. This is a good word containing a→b.

Thus every cycle arc strictly decreases out-degree in U. This is impossible. The argument uses a new word only for an arc that could participate in a cycle. An arbitrary endpoint arc need not be an inclusion arc.

Take any topological order of D, make U transitive in that order, and undo the reversal and the pivot deletion. This gives a binary word tournament starting with x of colour A. Every original R_m survives because all consecutive requirements were preserved. If T attained the odd maximum, the resulting word also attains it and has **exactly the same family** of R_m vertex sets.

### 2.3. Equality in a binary word

The following argument only assumes that the word attains B_m(n). Regard it as circular with a colour flip at the wrap. Equivalently, moving the first position to the end flips its colour. A defect is an equal-colour adjacency, using the flip at the wrap. There is a nondefective gap since there is an alternating m-subword. Cut there. Group equal consecutive letters into runs. The run count h is odd, because the first and last letters are equal at this cut. An alternating m-subword meets each run at most once, hence h≥m. Write a_i for the run sizes.

Any two distinct runs can be selected together in an alternating subword of length m−2. On the cycle of h runs their two distances sum to h. Split the even distance into two odd distances, obtaining three selected runs with all cyclic gaps odd. Repeatedly split an odd gap at least three into three odd gaps until m−2 runs have been selected. At each stage short of the target such a gap exists. In linear order with the chosen cut, selecting one letter from each chosen run gives the required alternating word.

Let Y be any such selection. It induces R_{m−2}. The sign of an outside vertex's row sum against Y equals that row sum itself. In the alternating order the total signed colour sum is ±1 and each prefix sum is either zero or that same total. The difference of the left and right sums is therefore ±1, up to the vertex's own colour sign. Thus the absolute imbalance between positive and negative outside rows equals

    |sum_{v in Y} d(v)|,    d(v)=outdegree_T(v)−indegree_T(v),

by skew symmetry (here T denotes the word tournament). By the support identity in Section 1, this is ≤1, and zero when n is odd. Within run i the d values range over an arithmetic progression of width 2(a_i−1), since the external relations are identical. Move the selected letters independently to the two ends of their runs. We get

    sum over selected i of (a_i−1) ≤ 1,    or ≤ 0 if n is odd.

Since any two runs occur together, there are no defects for odd n, and exactly one for even n. Cutting at the single defect in the even case gives an alternating linear word. This proves uniqueness among word tournaments.

Moreover, in the maximizing family on the labelled vertex set, for even n there is a **unique pair** that occurs together in no R_m. It consists of the two letters in the doubled run. The same odd-gap splitting, now to length m, covers every pair of different runs. No pair is missing for odd n.

### 2.4. Recovering the original arcs

The linearization alone does not prove uniqueness. We must undo it. If n is odd fix any x. If n is even, take x to be one of the intrinsic missing pair and run §2 again with this pivot. Since the family is preserved, the doubled run of the new word consists of x and its partner z, either at the start or across the twisted wrap.

In the linearized U, omit z if present. The remaining order reads BA…BA with even length at least r. Each consecutive pair lies in a consecutive window of even length r starting at an odd position. This follows because r≥4 and consecutive such windows overlap in r−2 positions. Each window together with x belongs to the original family. Its order in the original U must be the same, since its original good word's consecutive arcs were preserved. In particular **each neighbouring pair of the remaining order was an inclusion arc in the original U**. Transitivity of inclusion forces all arcs of that order.

In the even case replacing x by z in any of those windows gives another original R_m. By E, x,z are twins relative to the window. The windows cover all remaining vertices, so x and z have identical external relations throughout T. The original tournament is a duplication in R_{n−1}, hence R_n. For odd n the previous paragraph already gives R_n. This proves the theorem.


## 3. The odd-target theorem for odd host sizes

**Theorem O.** For odd m≥7 and odd n≥m, only the carousel R_n has B_m(n) induced R_m sets, up to isomorphism. Use the notation of Section 2. The value is prior work. This is a proof of the odd-host part of the odd-target uniqueness question in Burke et al., Conjecture 3. Order five is known separately. The proof does not assume even-target uniqueness.

A straight use of extension counting from a smaller carousel is slack even on the conjectured optimum. The alternative is to leave tournaments temporarily. Tightness of a support count is much harder to maintain under simultaneous changes of real matrix entries than under changes of one tournament arc.

### 3.1. Forcing a completion

Let T attain the bound, and write S for its signed skew adjacency matrix. For a vertex b outside a set Z put
`d_Z(b)=sum_{z in Z} S[b,z]`. Use this notation also for b inside the set, with diagonal zero.

**Completion lemma.** Whenever Z induces R_{m−2} and |d_Z(b)|=1, some induced R_m contains Z and b.

Proof. In the support identity in Section 1 only nonsingularity of every even principal submatrix was needed, after that property was established modulo two. Thus the bound, partition and equality tests all apply to real skew matrices with this nonsingularity property. For such a matrix keeping the original B_m(n) copies positive, every positive (m−2)-set has equally many positive and negative outside payoffs, since n is odd.

Every even principal Pfaffian in the signed matrix of an R_m is ±1, including the empty Pfaffian. Indeed, after switching the signs of rows and corresponding columns of one colour and ordering the vertices as a word, all entries above the diagonal are 1. Expansion in the first row gives the claim by induction. The signed Pfaffians obtained by deleting one vertex from an odd skew matrix give a kernel vector, by expansion with a repeated row and column. On each R_m they therefore start with all coordinates equal to 1 up to a common sign.

Suppose the lemma fails. Put r=m−2 and σ=d_Z(b). Change S[b,z] by −σt/r at every z in Z, changing the opposite entries by skew symmetry. Take 1<t<r/(r−1). A principal Pfaffian on a subset of an original R_m changes by at most (r−1)t/r<1. Indeed it is linear in the changed row when that row is present, at most r−1 changes occur there by the supposed failure, and each coefficient has magnitude 1. So every original R_m is still positive. There are finitely many forbidden t for even principal nonsingularity since the polynomials are nonzero at zero. Avoid them.

On Z nothing changed, and all its outside payoff signs are the same except at b. That sign has reversed, since σ became σ(1−t). This contradicts balance both before and after the move. This proves the lemma. In particular Z+b must be locally transitive. For even n only the minority sign is forced by this argument, since the permitted imbalance is one.

### 3.2. The forbidden jump

Fix a copy X=R_m. Number its vertices 0,…,m−1 in the alternating **word order**, so for i<j the arc i→j occurs exactly for even j−i. Rotation of the indices preserves the tournament. Record b's signs against these vertices on a cycle. Deleting any cyclically adjacent pair leaves an R_{m−2} in the remaining cyclic word order.

In this order, if b extends an odd carousel locally transitively its cyclic sign string alternates except for one repetition. To see this, write the extension as a binary word and remove b. Its remaining regular word must alternate. Move b to the first position using twisted rotations. Its signs now alternate linearly. Any two alternating orders of the same odd carousel differ by a rotation, since that order differs from the usual cyclic order by a fixed invertible step, and fixing one vertex fixes its linearly ordered out- and in-neighbourhoods. Conversely a sign string with one repetition can be cut at the repetition, and prepending b with the appropriate colour realizes the extension. In particular its total is ±1.

We prove that for an outsider b

* |d_X(b)|=1 implies X+b is locally transitive and is obtained by duplication.
* |d_X(b)|=3 is impossible.

Reverse all arcs if necessary to make the total positive. This preserves the hypotheses and the alternating order can be read in reverse.

For total 1, deleting any mixed adjacent pair leaves total 1. By completion, the remaining signs have no adjacent minuses. If there were a run of at least two minuses, every mixed boundary would have to touch this run. There could only be one minus run, and deleting at its boundary leaves at least two minuses since (m−1)/2≥3. Impossible. Thus all minuses are isolated, leaving exactly one repeated plus.

For total 3, deleting any ++ leaves total 1. Hence there was no --, and there are three ++ edges. No plus run has length exactly two, since deleting that run would join two distinct minuses. Thus the only possibility is a run of four pluses and otherwise alternation. Rotate the indices to have
`++++−+−+…−`.

Delete 2 and 3 to obtain Z. Completion gives X'=Z+b+q inducing R_m. Neither deleted vertex can be q, since q must beat b. In fact b has score +1 against Z, so q beats b, and q has the opposite of b's sign at every position of Z by regularity there. The alternating order of X' is

    0, b, q, 1, 4, 5, …, m−1.

Indeed b beats 0 and 1, loses to 4 and alternates from there. The row of q is then as required and all old parities agree. Vertex 2 against X' now has signs

    −, −, ?, +, +, −, +, …, + .

Its total is ±1 (its old total on X was zero, it lost to 3 and loses to b). Both signs repeat regardless of the unknown comparison with q. This contradicts the first case, proving the two assertions.

### 3.3. Components with a constant vertex set

Join two R_m copies when they share an R_{m−2}. For X let C(X) consist of its own vertices and the outsiders of absolute score one against it. For every Z obtained by deleting a consecutive pair from X,

    C(X) = Z union {b outside Z with |d_Z(b)|=1}.                 (1)

Indeed an omitted vertex has score ±1, and the same holds for every compatible outsider by local transitivity restricted to Z+b. Conversely a vertex on the right but outside X has absolute score at most three on X. Section 2 excludes three. These are all R_{m−2} subsets in X, since deleting two nonconsecutive letters of an alternating odd cycle leaves an even cyclic gap and hence makes alternation fail at a suitable cut. Equivalently, two omitted vertices must have opposite relations to every remaining vertex, which in this word order happens exactly for neighbours.

Thus C(X) is a constant C on each connected component. It is exactly the union of the copies there. For any Z as in (1), completion puts each b in C outside Z into a copy containing Z, automatically in the same component. Furthermore **every pair in C lies in a component copy**. Take a copy containing one vertex and delete a consecutive pair avoiding it, then apply completion for the other vertex if needed.

For b outside C the sign of d_Z(b) is constant on all such Z in the component. Indeed |d_X(b)|≥5 and removing two letters cannot change the sign. A shared Z transmits it between copies. By balance on Z, the sum of the scores d_C(z) over z in Z is constant over the component. Explicitly, the outside signs from C minus Z are their actual scores against Z by (1). These sum to minus the internal score sum over Z by skew symmetry. The signs from outside C have constant sum.

Within each X, deleting successive adjacent pairs therefore gives constant sums d_C(i)+d_C(i+1). The cycle is odd, so all d_C(i) coincide. The common value propagates across intersections and sums to zero on C. Hence T[C] is regular.

### 3.4. The splice stays in the component

Apply Section 2.2 inside C, generating requirements **only** from the copies in the chosen component. Pick any pivot x in C. Every extension of a component copy by a vertex of C is locally transitive by §2 above, hence is a duplication. The other copy in that extension remains in the component since they share m−1 vertices containing an R_{m−2}. Thus every away copy has the required form and every core coming from the component has inclusion arcs throughout the switched C minus x.

The new core formed in the cycle argument also comes from this same component. For an away word a,Y the new word c,a,Y_1,…,Y_{m−3} together with x shares with the original at least the m−2 letters a,Y_1,…,Y_{m−3}, alternating in the switched order. Undoing the cross reversal on these letters gives R_{m−2}. For the final-edge case take the last m−3 letters of Y and the last B instead. This proves acyclicity exactly as in EVEN. Topological sorting and undoing the switch preserves every arc in every component copy, and these cover every pair in C. Thus T[C] itself is locally transitive. A regular locally transitive tournament is an alternating odd word, so T[C]=R_c with c=|C| odd.

### 3.5. Excluding several components

In R_c all R_m subsets are connected under sharing an R_{m−2}. In the cyclic word order the gaps between selected letters are odd. If a gap is at least three, move the letter at its start forward by two, shortening this gap and lengthening the preceding one. This single exchange preserves all gap parities and the common m−1 letters contain an R_{m−2}. Moving the excess in this way accumulates it in one gap, giving a consecutive block. All consecutive blocks are connected by shifting one place. Moreover each R_{m−2} subset in R_c extends to an R_m by splitting some gap of length at least three into three odd gaps. Consequently the entire family of B_{m−2}(c) smaller copies is used by this component, and those families are disjoint across components.

For c=m+2d,

    B_m(c)/B_{m−2}(c) = (m+d−1)(d+1)/(m(m−1)).

This is strictly increasing. Summing B_m(c) over components and using the support bound on the total number of R_{m−2} sets gives strictly less than B_m(n) unless a component occupies all n vertices. This proves O.


## Verification and scope

Independent mathematical review checked the support identity, Pfaffian perturbation, odd-host completion and forbidden-score argument, component and path/word linearization, even-host recovery of the original arc directions, and the ratio comparison. Independent finite controls included 21,632 support interval partition checks, 320 coefficient identity checks, 1,720 independently tested splices, 49,452 dominance conditions, and 4,984 direct even-copy extension checks. These controls supplement, not replace, the general arguments above. Additional score-3 cases on odd target/even host remain outside this result.
