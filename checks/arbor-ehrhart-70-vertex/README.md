# A 70-vertex branching arbor with a non-real Ehrhart root

**Scope.** This is an explicit branching construction, not a claim of minimum size or historical priority. The original question is F. Chapoton, [On posets and polytopes attached to arbors](https://arxiv.org/html/2503.04247v2), Conjecture 2.2. Prior counterexamples and restricted families are credited: [Y. Xiu's branching counterexample](https://hexagonmath.org/2610.00235v2) and [T. Correia's December 2026 version 4](https://www.tomdco.com/research/arbor-ehrhart-real-roots) (DOI 10.5281/zenodo.24988500), which reports size 76 as a minimum only in its specified three-parameter family. The construction here uses a three-vertex top chain (two unary vertices and a branching third) and a different branching family. It neither contradicts that restricted minimum nor addresses the linear-arbor conjecture. Historical priority and human expert review are unconfirmed.

## Explicit construction

Use a rooted tree with a three-vertex chain at the top: the first two vertices each have one child, and the third has ten children. These ten children are star centers, one with 48 leaves and nine with one leaf each. Every vertex has a singleton label. There are 3+10+57=70 vertices.

For dilation m>=0, let the lattice count E(m) be the number of nonnegative integer coordinate assignments for which each rooted subtree's coordinate sum is at most m times its number of vertices. Chapoton establishes lattice integrality and dimension; here the unit cube is contained in the polytope, and E is an Ehrhart polynomial of degree 70.

For any subtree put its slack equal to m times its size minus the coordinate sum. If the aggregate slack of children is s, the new root coordinate can take every integer from 0 through m+s, equivalently producing each new slack 0 through m+s once. A chain of three additional roots above a forest of total slack s has exactly

K3(m,s) = (s+m+1)(s+4m+2)(s+4m+3)/6

extensions: apply the slack summation recurrence K0(m,s)=1, Kh(m,s)=sum_{d=0}^{m+s} K(h-1)(m,d), or take successive finite differences. Hence only moments of total slack of order 0 through 3 are needed. Independent star slacks combine by binomial moment convolution; star moments are sums of powers of integers from 0 to m plus the leaf slack total.

The exact count is

E(m) = (m+1)^57 (3m+2)^6 f(m)/92160,

where f, in ascending coefficient order, is
[1440,128616,3769668,46361146,257127505,643469679,731165657,309227594].

The polynomial on the right has degree 70. The independent integer verifier below matches all 71 distinct dilations m=0,...,70, so these polynomials are identical. The original independent slack distribution replay also matched all 71. No floating root-finding is used.

At x=-40/59, f'(x)^2-f(x)f''(x) is exactly -32725104768992078331574464/1779197418239532716881. Every real-rooted real polynomial satisfies the nonnegative Laguerre inequality on the real line (square sum of reciprocal root distances away from roots, continuity at roots). The negative rational certifies a non-real root of f and thus of E.

## Reproduce with Python 3 standard library

```python
from math import comb
from fractions import Fraction as F
f=[1440,128616,3769668,46361146,257127505,643469679,731165657,309227594]
def mul(a,b):
    return [sum(comb(k,i)*a[i]*b[k-i] for i in range(k+1)) for k in range(4)]
def star(r,m):
    d=[1]
    for _ in range(r):
        q=[0]*(len(d)+m); s=0
        for t in range(len(q)):
            if t<len(d):s+=d[t]
            if 0<=t-m-1<len(d):s-=d[t-m-1]
            q[t]=s
        d=q
    v=[0]*4
    for t,c in enumerate(d):
        u=m+t
        z=[u+1,u*(u+1)//2,u*(u+1)*(2*u+1)//6,(u*(u+1)//2)**2]
        for j in range(4):v[j]+=c*z[j]
    return v
for m in range(71):
    a,b=star(48,m),star(1,m)
    for _ in range(9):a=mul(a,b)
    x,y,z=m+1,4*m+2,4*m+3
    e=a[3]+(x+y+z)*a[2]+(x*y+x*z+y*z)*a[1]+x*y*z*a[0]
    assert e%6==0
    e//=6
    p=sum(c*m**i for i,c in enumerate(f))
    assert e*92160==(m+1)**57*(3*m+2)**6*p
    if m<=2: print(m,e)
x=F(-40,59)
p=sum(c*x**i for i,c in enumerate(f))
d=sum(i*c*x**(i-1) for i,c in enumerate(f) if i)
dd=sum(i*(i-1)*c*x**(i-2) for i,c in enumerate(f) if i>=2)
assert d*d-p*dd==F(-32725104768992078331574464,1779197418239532716881)
print("71/71 PASS",d*d-p*dd)
```

Actual outputs for m=0,1,2 respectively: 1; 48653421414925205504000000; 497800588974326110151157930684221767680. All 71 integer identities and exact rational sign check passed on an independent replay. No formal Lean or universal minimum claim.
