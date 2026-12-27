# Real-rooted face polynomials need not have a flag realization
Bell and Skandera asked about simplicial complexes, and the recent [Liu–Zhang preprint](https://arxiv.org/html/2612.23850v1) proves balanced realization. A flag complex is more restrictive. The following is a counterexample to that stronger property, not to either original question. Historical priority is not claimed.

For integers k≥0, m≥k+2, the minimum triangle count among K4-free graphs with 3m vertices and 3m²−k edges is
[
m^3-km+min_{uinmathbb Z_{ge0}}(u^3-ku).
]
Use [Kang–Pikhurko, Theorem 1](https://matstud.org.ua/texts/2005/24_1/24_1_012_020.pdf), which gives the Brouwer nontripartite bound 3m²−m+1. Every graph here is therefore tripartite. Write part sizes m+x,m+y,m+u with u the maximum offset, x+y+u=0. Let l=(x²+y²+u²)/2, so there are k−l missing edges. The complete triangle count is m³−lm+xyu; each missing edge destroys at most m+u triangles. Since xy=u²−l the bound is m³−km+u³−ku. Take an integer minimizer u among floor/ceil(sqrt(k/3)), and x=−floor(u/2), y=−ceil(u/2); l=ceil(3u²/4)≤k. Delete k−l edges between the two smaller parts, whose triangle sets are disjoint. There are enough such pairs since each part size at least m−u≥sqrt(k) (for k≥3 use u≤2sqrt(k/3); k≤2 directly). This attains the bound.

At m=9,k=7, the bound is 660. But δ³−7δ+7 has positive discriminant 49 and its shifted roots 9+δ are positive (sum δ²=14). Thus the product of (1+(9+δ)t) is exactly 1+27t+236t²+659t³, with simple negative roots. A balanced realization is a complete (9,8,10) tripartite graph with six edges removed between the first two parts, followed by deletion of one triangle face alone. A flag realization would have to have at least 660 triangles, impossible.

An unbounded family follows by k=3h²+3h+1, h≥1, d=2h³+3h²+h, m≥k+2. The integer minimum is −d at h,h+1; at h+1/2 the cubic is −d−(6h+3)/8. For every integer 1≤j≤floor((6h+3)/8), the polynomial with coefficients (1,3m,3m²−k,m³−km−d−j) has simple real negative roots, by the positive discriminant of δ³−kδ+d+j and m>sqrt(2k), yet is below the flag triangle bound. Removing j triangle faces from an extremal tripartite complex supplies a balanced realization. 

Independent exact checks: 501 k=0..500 parameter cases, 156161 integer part profiles, all agree with formula. Exact discriminants h=1..500 all positive, max tested gap375. These are parameter checks using the tripartite theorem, not all arbitrary graph enumeration. Related general triangle minimum work: [Liu–Pikhurko–Staden](https://arxiv.org/abs/1712.00633). Original [Bell–Skandera](https://www.lehigh.edu/~mas906/papers/logc.pdf). No global firstness or smallest counterexample claim.
