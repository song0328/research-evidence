# An exact greatest-inner polymatroid criterion for chordless cycles

**Scope.** A mathematical result for a finite chordless cycle, with fixed singleton ranks and upper bounds on adjacent pairs. It is not a theorem for arbitrary graphs. The proof and finite construction below were independently checked. Historical priority is not established.

Let the vertices be indexed cyclically, with fixed nonnegative singleton values (w_i), edge caps (q_i\ge\max(w_i,w_{i+1})), and \(\delta_i=(w_i+w_{i+1}-q_i)_+\). Put (m=\min_i\delta_i\). We consider normalized, monotone, submodular rank functions f with these singleton values and (f(\{i,i+1\})\le q_i\).

For proper U define
\[
 C(U)=\sum_{i\in U}w_i-\sum_{i,i+1\in U}\delta_i,
\]
and (C(V)=\sum w_i-\sum\delta_i+m\). Define (f_0(S)=\min_{U\supseteq S}C(U)\). The path/tree union bound follows by repeated submodularity along a spanning forest, so every admissible f satisfies (f\le f_0\).

**Theorem 1 (pointwise attainment).** Every coordinate of (f_0\) is attained by a coverage polymatroid with the original singleton and pair constraints. For a cyclically ordered selected set S of at least two vertices, let P range over its consecutive-selected arcs and set \(\beta_P=(\sum_{e\in P}\delta_e-\sum_{i\in\operatorname{int}P} w_i)_+\). Then
\[
f_0(S)=\sum_{i\in S}w_i-\sum_P\beta_P+\min_P\beta_P.
\]
The empty and singleton coordinates are fixed. Each \(\beta_P\) is at most every edge discount within its arc: after excluding one edge, charge the other edges to distinct internal vertices, each of sufficient width. Partial inclusion in an unfilled gap adds nonnegative attached path/forest cost. Filling a whole gap changes the cost by its negative raw gain. Minimizing proper and full supersets therefore gives the stated formula (the full-set surcharge m is handled by the arc containing a minimum-discount edge).

Construct sets for selected vertices by a common atom of mass \(\min\beta\) and residual intervals along the reduced cycle cut at a minimum \(\beta\) edge. Consecutive residual overlaps are \(\beta-\min\beta\); union mass is the stated formula. For two selected vertices choose overlap equal to the larger of the two arc debts. Extend each omitted arc independently as follows. If prescribed endpoint sets have overlap at least \(\beta_P\), the first omitted vertex of width w needs overlap \(\delta\) with the left endpoint and \(\beta_{rest}\) with the right. Since \(\beta_P=\max(0,\delta+\beta_{rest}-w)\), choose endpoint subsets of those sizes maximizing their common part. Their union has mass at most w. Complete it with fresh atoms and recurse. This leaves both selected endpoints untouched, and disjoint interiors of the omitted arcs allow independent extensions. Thus the coverage rank realizes the desired coordinate while satisfying every original edge cap.

**Theorem 2 (greatest rank).** Let
\[
 G(A)=\sum_{i\in A}w_i-\sum_{e\text{ incident to }A}\delta_e+m\quad(A\ne\varnothing),
\]
with (G(\varnothing)=0\). A greatest admissible rank exists exactly when (m=0\), or there do not exist two nonempty, disjoint, nonadjacent connected arcs A,B with (G(A)>0,G(B)>0\). When it exists, it equals (f_0\).

Proof: write (H(A)=\max_{Z\subseteq A}G(Z)\), so (f_0(V\setminus A)=C(V)-H(A)\). For separated disjoint A,B, the exact relation is (H(A\cup B)=\max(H(A),H(B),H(A)+H(B)-m)\). The complementary submodular gap is therefore \(\min(m,H(A),H(B))\). The only potentially failing submodular inequality for C has proper arguments with full union and no edge between the exclusive parts; taking minimizing supersets transfers the other inequalities to (f_0\), and the complement test handles these exceptional pairs. Any H-positive set contains a connected G-positive component, because G on disjoint components is their sum minus the repeated positive surcharge. This proves the if-and-only-if submodularity test. Theorem 1 makes (f_0\) the pointwise envelope of attainable ranks, so non-submodularity rules out a greatest rank, rather than merely ruling out one proposed construction.

**Controlled exact witness.** Take six cyclic vertices, (w=(3,4,2,3,4,3)/4\), every adjacent cap 1, and \(\delta=(3,2,1,3,3,2)/4\). All singleton removal scores are nonpositive, but arcs \(\{0,1\}\) and \(\{3,4\}\) each have score (1/4\). The attainable full-set maximum is (3/2\), and the attainable maximum for \(\{2,5\}\) is (5/4\). Their sum cannot be attained together: the two complementary arc caps give a joint upper bound (5/2\). The separate gap is (1/4\).

An exact brute-force verification of the envelope and violation, scaled by four:
```python
from itertools import combinations
w=[3,4,2,3,4,3]; d=[3,2,1,3,3,2]; n=6; V=63
S=lambda s:[i for i in range(n) if s>>i&1]
C=[sum(w[i] for i in S(s))-sum(d[i] for i in S(s) if s>>((i+1)%n)&1)+(min(d) if s==V else 0) for s in range(64)]
f=[min(C[t] for t in range(64) if t&s==s) for s in range(64)]
assert (f[63],f[36],f[60],f[39])==(6,5,5,5)
bad=[(s,i,j) for s in range(64) for i,j in combinations(range(n),2) if not s&((1<<i)|(1<<j)) and f[s]+f[s|1<<i|1<<j]>f[s|1<<i]+f[s|1<<j]]
assert bad==[(36,0,3),(36,0,4),(36,1,3),(36,1,4)]
print('PASS')
```
Independent exact coverage construction checked all 64 coordinates, with 156 intermediate-set allocations, and the fixed coordinate extrema also agreed with direct finite rank constraints. No speed or real-world causal gain is inferred.

Background: Schrijver's *Submodular functions and polymatroids* (standard submodular terminology and modular restriction), https://page.math.tu-berlin.de/~felsner/Lehre/SemMatS/Literatur/Schrijver-44%3ASubmod%2BPolymat.pdf; ordinary coverage polymatroid examples in https://theory.stanford.edu/~jvondrak/data/pack_bases.pdf. The fixed six-vertex topology was motivated by the official SciPy 1.17.0 CLRS flow fixture, https://github.com/scipy/scipy/blob/v1.17.0/scipy/sparse/csgraph/tests/test_flow.py; our widths/caps are a controlled mathematical interpretation, not that benchmark's flow objective. Focused prior search did not locate this exact combined characterization, which does not establish priority.
