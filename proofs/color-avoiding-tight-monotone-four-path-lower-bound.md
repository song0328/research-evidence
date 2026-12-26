# A superlinear lower exponent for color-avoiding tight monotone 4-paths

## Claim and limits

For integers $q\ge3,m\ge1$, there is a $q$-coloring of the 4-subsets of an ordered set of $2^{m^{q-1}}$ vertices with no tight increasing path of $2m^2+2$ edges using at most two colors. Consequently $N_4(n;q,2)\ge 2^{\Omega_q(n^{(q-1)/2})}$. In particular the four-color exponent is at least $3/2$. This is a scoped partial improvement, not a solution of the full exponent-two question, and historical priority and external review are unconfirmed.

The notation and motivating question are from Q. Lin and L. Niu, [Ramsey numbers for color-avoiding monotone paths, §8](https://arxiv.org/html/2612.37026v1#S8), Problem 8.2. The classical ordered binary stepping-up and lexicographic graph-coloring tools are credited; see also Choi, Lee and Tran, [arXiv:2605.12318v2](https://arxiv.org/html/2605.12318v2), particularly their lexicographic and stepping-up framework. The present ingredient is the directional permutation plus deletion of local minima; we do not claim those standard tools as new.

## Construction and proof

Set $r=q-1$, $M=m^r$, and lexicographically order the $r$-tuples of digits from $0$ through $m-1$. Fix a permutation $\pi$ of the coordinates without fixed points. For distinct levels $a,b$, let $i$ be their first differing coordinate. Give the directed pair color $i$ if $a<b$, and $\pi(i)$ if $a>b$.

A walk of one directed color $d$ has at most $m^2$ levels: project to coordinates $d,\pi^{-1}(d)$, in their original priority order, reversing the order of coordinate $\pi^{-1}(d)$. Each forward or backward step strictly increases that projected lexicographic pair. Separately any monotone walk using at most two directed colors has at most $m^2$ levels, by projecting to those two coordinates in the increasing case or their permutation preimages in the decreasing case.

Order the binary words of length $M$ numerically. For $u<v$, let $\delta(u,v)$ be their largest differing bit. Along an increasing sequence, each contiguous block of adjacent deltas has a uniquely attained maximum: all its words agree above that bit and the bit switches from zero to one only once. Thus adjacent deltas differ and a valley $x>y<z$ has $x\ne z$.

Color an ordered quadruple according to its successive deltas $x,y,z$: a peak $x<y>z$ receives 0; a strictly increasing triple receives the directed color of $(y,z)$; a decreasing triple receives that of $(x,y)$; a valley receives that of $(x,z)$. All choices are well-defined, exhaustive, and use only $q$ colors.

Consider a path with $L$ successive deltas (therefore $L-2$ edges), using at most two colors. If its palette includes 0, all nonpeak triples have at most one other color. Delete internal local minima, never adjacent, retaining $R$ entries, so $L\le2R-1$. A retained adjacency spanning a deleted minimum has the directed color selected by that valley. A retained original increasing adjacency has a preceding smaller delta unless its first point is the initial endpoint (otherwise a local minimum would have been deleted). A retained decreasing adjacency similarly has a following smaller delta unless its end is the terminal endpoint. Consequently after dropping the first and last retained entries, all adjacent directed pairs have that one nonzero color. The walk bound gives $R\le m^2+2$, hence $L-2\le2m^2+1$. If no nonzero color occurs the same argument is vacuous for walks of length at most one and excludes longer retained walks.

If the palette excludes 0, the absence of peaks makes the delta sequence one decreasing arm followed by one increasing arm, sharing a minimum. All but the last endpoint of the decreasing arm and all but the first endpoint of the increasing arm form monotone walks using at most two directed colors, by the choice of first or last pair in the respective triples. Each arm has at most $m^2+1$ entries. The path therefore has at most $2m^2-1$ edges.

The required path cannot occur. The asymptotic inequality follows by taking $m=\lfloor\sqrt{(n-2)/2}\rfloor$ for large $n$. No enumeration or external solver is a logical premise.

## Reproduction

For a small independent check, generate the directed level graph by the coordinate rule; each monochromatic graph is acyclic and the longest directed walk has exactly $m^2$ vertices for tested $(r,m)=(2,2),(3,2),(3,3),(4,3),(5,3),(3,4)$. At $q=3,m=2$ enumerate the ordered subsequences of length at least four of the 16 binary-word vertices, evaluate each consecutive quadruple by the rule, and record maxima for the three two-color palettes: 5,5,2 edges, all below the bound. A separate actual $q=4,m=2$ exhaustive quadruple DP gives pair-palette maxima 7,7,7,4,4,4. Setting the permutation to the identity removes the two-coordinate strict-increase argument; this mutation is not covered. These checks accompany rather than replace the proof.
