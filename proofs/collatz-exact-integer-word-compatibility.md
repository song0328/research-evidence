# Exact integer compatibility of repeated and adjacent Collatz parity words

This note is a scoped application of classical affine parity-vector arithmetic, not a solution of the Collatz conjecture or a claim of historical priority. See J. C. Lagarias, *The 3x+1 Problem and Its Generalizations* (1985), equations (2.5)–(2.6) and Theorem B: https://web.williams.edu/Mathematics/sjmiller/public_html/372Fa15/addcomments/Lagarias_3x%2B1AndItsGeneralizations.pdf .

Let T(n)=n/2 for even n and (3n+1)/2 for odd n. For a binary parity word W of length k with q ones, put A=3^q, D=2^k and compute C starting with zero: at step i (zero-based), if the bit is one set C=3C+2^i; otherwise leave C. Then T^k(x)=(Ax+C)/D for the prescribed word. Integrality of this affine expression precisely fixes its single starting residue modulo D: the coefficients are odd on x, so the congruence has one solution; the parity-word bijection can also be shown inductively. Positive starts in that class follow the word.

## Repeated word

For m repeats of a word with A≠D, the composite numerator is A^m x+C sum_(j=0)^(m−1) A^(m−1−j)D^j. Multiplying by A−D and using gcd(A,D)=1 shows a necessary divisibility: D^m divides (A−D)x+C. In particular if A<D, G=D−A, x≤X and C is not a multiple of G, then the nonzero absolute integer |C−Gx|≤max(C,GX) must be at least D^m.

Example length65, q41:
W=11101011010110110101101101101011011010110110110101101101011011010.
A=36472996377170786403, D=36893488147419103232, C=359221628202603581579, G=420491770248316829. C mod G=121656410541009613. For X<2^71, max(C,GX)<D², forbidding two complete repeats under this specified input cap. In contrast a coefficient-only ratio initially 9/4 admits 70 repeated blocks before the complete-block ratio drops below 1, by exact rational comparisons, which is not actual integer feasibility. This example makes no assertion that the word must occur.

## Shifted words of equal length and norm

If W,V have the same A,D and affine constants C_W,C_V, write y=(Ax+C_W)/D and t=y−x. A valid adjacent pair requires first-word integrality and A t+(C_V−C_W)≡0 mod D; this follows by substituting A y+C_V=D y+A t+(C_V−C_W). Conversely the two integrality conditions suffice for the actual words at positive states.

Take the two 70-bit words

W=1101101101011011010110110110101101101011011011010110110101101101101001

V=1101101101011011010110110110101101101011011011010110110101101101101010.

Both have q44, A=984770902183611232881, D=1180591620717411303424; C_W=10822553382885586083893 and C_V=10527405477706233258037, difference −D/4. Since A≡1 mod4, t≡D/4 mod D. At 1≤x≤X=2^71, the exact inequalities 4(D−A)X<3D² and 4 C_W<D² force −3D/4<t<D/4, excluding all such t. This proves conditional incompatibility for this pair and this cap, not for the reverse pair or arbitrary Collatz trajectories.

## Unequal adjacent words and three-word glue

Let W1 map x to y and W2 require start residue r2 modulo D2. Set t=y−x, G=A1−D1 ≠0. Then x=(D1 t−C1)/G, y=(A1 t−C1)/G. Exact integrality and W2 compatibility are A1 t≡C1+G r2 (mod |G|D2); positivity and the state cap become interval bounds on t. gcd(A1,|G|D2)=1. For W1=1110 (27,16,19), W2=101 (9,8,7), r2=1, cap x,y≤20, t∈[2,8] but 27t≡30 mod88 forces t≡50 mod88. Hence no admissible adjacent pair in that cap. Positive out-of-cap check: 71→121→137.

For three words, the boundary y immediately after W1 must satisfy y≡D1⁻¹ C1 (mod A1) from first-word inversion and y≡−(A2A3)⁻¹(A3C2+D2C3) (mod D2D3) from composition of the remaining two. The coprime moduli have one CRT class; intersect the allowed state intervals. At cap4 for every intermediate state, pair10 exists (1→2→1) and pair00 exists (4→2→1), while triple100 does not: its only positive start capable of first odd step without exceeding4 is1, which reaches 1 after two steps and the last even bit fails. This illustrates why separate pair feasibility does not ensure a common trajectory.

## Reproducible arithmetic checks (Python standard library)

```python
def affine(w):
    A,D,C=1,1,0
    for i,b in enumerate(w):
        if b=='1': A*=3; C=3*C+2**i
        D*=2
    return A,D,C

w65='11101011010110110101101101101011011010110110110101101101011011010'
a,d,c=affine(w65); g=d-a
assert (a,d,c)==(36472996377170786403,36893488147419103232,359221628202603581579)
assert c%g==121656410541009613
assert max(c,g*2**71)<d*d
assert 9*a**70>=4*d**70 and 9*a**71<4*d**71
w='1101101101011011010110110110101101101011011011010110110101101101101001'
v='1101101101011011010110110110101101101011011011010110110101101101101010'
a,d,c=affine(w); a2,d2,c2=affine(v)
assert (a,d)==(a2,d2)==(984770902183611232881,1180591620717411303424)
assert (c,c2)==(10822553382885586083893,10527405477706233258037)
assert c2-c==-d//4 and a%4==1 and 4*(d-a)*2**71<3*d*d and 4*c<d*d
assert (27*50-30)%88==0
assert all((27*t-30)%88 for t in range(2,9))
def walk(x,w,cap=None):
    for b in w:
        if x%2!=int(b):return None
        x=(3*x+1)//2 if b=='1' else x//2
        if cap is not None and x>cap:return None
    return x
assert walk(71,'1110')==121 and walk(121,'101')==137
assert walk(1,'10',4)==1 and walk(4,'00',4)==1
assert all(walk(x,'100',4) is None for x in range(1,5))
print('exact scope controls pass')
```

These examples use exact integer arithmetic independently of numerical approximation. They restrict specified parity-word families under explicit caps and do not establish that particular words occur in every trajectory, nor global descent.
