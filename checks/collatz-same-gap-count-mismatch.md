# Same-gap Collatz synchronous merge horizons

Consider T(x)=x/2 for even x and (3x+1)/2 for odd x. For k≥1, put P=2^(18k), D=5(P−1)/9, h=2D/3=10(P−1)/27. All odd starting pairs at gap h share first odd step; normalized positive x≡2 mod3, gap D odd divisible3.

## Equal odd-count minimum
A length L parity word with q odds at indices i_j has affine constant A=sum_j 3^(q−j)2^i_j. Its endpoint is (3^q x+A)/2^L and its initial residue is unique mod2^L. Two normalized starts at gap D with equal q merge iff A_low−A_high=3^qD; differing last parity ensures first merge. The max possible gap for fixed q is (2^(L−q)−1)(1−(2/3)^q), decreasing in q. For q=1 and odd D the first merge requires 3D+1=2^(L−1), impossible because 3D+1=(5P−2)/3 lies strictly between P and 2P. For q≥2 all shorter lengths than L=18k+2 impossible by affine max; at L q2 max attained with low word zero^(L−2)11 and high word 11zero^(L−2). Positive starts N=(11·2^(L−1)−1)/3 and M=N+h yield first merge L+1 original steps. This proves exact minimum H_eq=18k+3 in the equal-count regime.

## Exactly one count difference, exact minimum 14
For normalized length L≤13, if larger y has extra odd, equality requires affine difference 3^q(2x+3D), impossible by maximum ≤2^L/6 after division, since D≥145635. If smaller x has extra odd, write C=(A_low−A_high)/3^q, y=3x+C and x=(D−C)/2. Necessarily C≡5 mod6. q0 cannot satisfy congruence. Exact earliest/latest odd-index affine extrema over 1≤q<L≤13 bound −1364<C≤3413. Thus 797 integer C in [−1363,3413] step6.

For each C let a=(9C+5)/2, x*=−a/9,y*=−(a+5)/9; actual normalized x,y differ by t=5·2^(18k)/18 and 3t, both divisible by2^17 in odd-denominator residues. Parity words through 13 steps are preserved. On integers define S(z)=z/2 for even and (3z−9)/2 for odd, T(−z/9)=−S(z)/9. When counts differ1 with smaller extra odd, translations exactly cancel; an earlier merge would preserve count difference. Direct checking all797 integer pairs (a,a+5) by S through13 gives sole first merge with lower extra one at C611, L13, counts4/3. None before.

Witness for all k: N=D/3−204, M=D−204 (positive odd). Normalized words 0000001001011, 1100001000000 have affine constants16576,79: difference16497=27·611. Actual original first merge14, counts5/4. At k1 h97090, starts48341 and145431, endpoint719. At k2 and k3 direct original arithmetic gives same14. Hence H_one=14 exactly; H_one/H_eq→0.

Independent replay of the finite check:
```python
S=lambda z:z//2 if z%2==0 else (3*z-9)//2
hits=[]
for C in range(-1363,3414,6):
    a=(9*C+5)//2; x,y=a,a+5; p=q=0
    for j in range(1,14):
        p+=x%2; q+=y%2; x,y=S(x),S(y)
        if x==y:
            if p==q+1: hits.append((C,j,p,q))
            break
assert hits==[(611,13,4,3)]
```

Affine iteration and parity residues are established, e.g. [Lagarias, The 3x+1 Problem and Its Generalizations (1985)](https://web.williams.edu/Mathematics/sjmiller/public_html/372Fa15/addcomments/Lagarias_3x%2B1AndItsGeneralizations.pdf). Scope is same-gap comparison for exactly these two count relationships, not a proof of general convergence, other mismatch counts, or historical priority.
