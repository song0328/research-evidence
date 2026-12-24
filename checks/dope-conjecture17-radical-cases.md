# Counting Dope Matrices, Conjecture 17: square-root case and infinitely many examples in every algebraic degree

Independent exact audit, 2026-12-24. Scope: ordered distinct triples (0,1,z). Primary: Alon, Kravitz and O'Bryant, [Counting Dope Matrices](https://arxiv.org/html/2205.09302v2), §8, Conjecture 17, explicitly identifies square roots of positive rationals as an unresolved case. The published [Journal of Algebra article](https://doi.org/10.1016/j.jalgebra.2023.01.006) and source revision credit [Bisain](https://arxiv.org/abs/2209.13811) for generic Conj. 15, not Conj. 17. Targeted comparison with these primary sources; historical priority remains unconfirmed.

## Statements
1. If positive rational q and z²=q, then dope-equivalence to (0,1,z') implies z'=z or its algebraic conjugate. If z is rational use the original paper's degree-1 observation; the nonsquare case follows below.
2. For each integer k>=2 infinitely many irreducible binomials x^k-q have the same implication for each root. This is not a classification of all degree-k algebraic numbers.
3. For z=i sqrt(q), the implication also holds for q=1,2,3,4,5 and their reciprocals. General negative rationals remain open.

A dope row records the vanishing/nonvanishing of each derivative, not its value. Equivalence means these sets of exact zero-pattern matrices coincide at every degree. Field conjugation provides the reverse implication, already known in the source.

## Sparse proof interface
Let F_k(t)=t(t-1)...(t-k+1), A,B>=k, n=max(A,B), q=F_k(A)/F_k(B)>0. P=F_k(B)x^n-F_k(n)x^(n-k). The zero pattern at 0 forces exactly two nonzero monomials in any realization. At 1 derivative n-B vanishes, forcing the coefficient ratio -F_k(n)/F_k(B). At z with z^k=q derivative n-A vanishes. For any equivalent z' this same row forces (z')^k=q, by factoring the nonzero power of z' and F_{n-A}(n-k). Thus if x^k-q is irreducible, all equivalent parameters are its algebraic conjugates. The full zero patterns are defined by this actual P; at 1 and z only the single indicated derivative vanishes, by strict increase of F_k on integers >=k. No assumption that determinant zero alone supplies a realization.

For k=2 and q=a/b in lowest terms nonsquare, D=ab nonsquare. Pell's theorem gives positive integers u,v with u²-Dv²=1. Square the unit if needed so u odd and v even. Set X=u+av,Y=u+bv (odd >1). Then bX²-aY²=(b-a)(u²-abv²)=b-a. A=(X+1)/2,B=(Y+1)/2 satisfy bA(A-1)=aB(B-1), proving q is precisely a falling-factorial ratio. Example sqrt(2): A=4,B=3, P proportional to x^4-2x². At 0 the only nonzero derivatives have orders 2 and 4; derivative 1 at 1 and derivative 0 at z vanish. This directly forces (z')²=2.

Every k>=2: choose prime p>k, A=p+p²t, B=k, t>=0. q=binom(A,k) has p-adic valuation 1, hence x^k-q is irreducible by Eisenstein. q grows strictly with t; all k roots are algebraic conjugates. Both Pell existence and Eisenstein are classical, credited.

## Imaginary cases
For q=1,2 use P=x^6-3x²+2. Support and P(1)=P'(1)=0 pin it. For q=1, P'(z')=0 forces (z')^4=1; for q=2, P(z')=0 forces ((z')²-1)^2((z')²+2)=0. Exclude ±1 using distinctness and the already-known rational case. For q=3 use P=x^7-7x³+6x, pinned by value and second derivative at 1. P(z')=0 forces z' times ((z')²-1)((z')²-2)((z')²+3)=0; previous real-square result and rational case exclude ±sqrt(2), ±1.

For q=4, P=x^12-33x^8+288x^4-256. At 0 support {0,4,8,12}; at 1 value and derivative 6 vanish. A common realization is H(x^4) for cubic H, whose leading-normalized quadratic coefficient is -33 by the derivative ratio F4(12)/F4(6)=33. At z' both value and first derivative vanish; y=(z')^4 is a double root of H. If y=1 then z'=±1,±i excluded by earlier cases/equivalence; otherwise H=(X-1)(X-y)^2 up to scale, hence 1+2y=33 and y=16, so z'=±2 or ±2i; real rational cases excluded.

For q=5, P=x^11-66x^7-160x^5+225x^3. Support forces x^3 H(x²), H monic quartic with cubic coefficient 0. At 1 value and derivative 6 vanish, so quadratic coefficient -66 by F4(11)/F4(5)=66. At z', y=(z')² is double root. y=1 excluded; other root is -1-2y. Thus 3y²+2y+1=66, giving y=-5 or 13/3. Prior positive-square theorem rules out real sqrt(13/3), leaving ±i sqrt(5). Reciprocal follows by permuting ordered rows to (0,z,1) and scaling by 1/z, which preserves zero patterns.

## Independent controls
Independent Python direct falling factorial and exact Fraction computation, not author's derivative recurrence: 136 triangular ratios with numerator/denominator <=16 found by actual A,B<=300 enumeration, 7,164 derivative judgments at 1 and z; 120 radical-family instances k=2..9, primes 11,13,17,19,23 and t=0,1,2, 74,736 judgments; all exact. Imaginary five polynomials directly checked all derivative orders, actual zeros at 1 respectively {0,1},{0,1},{0,2},{0,6},{0,6}; at i sqrt(q) respectively {1},{0},{0},{0,1},{0,1}. The gap-two construction cannot certify negative q alone; general negative q, arbitrary algebraic parameters, minimum witness degree, and empirical causal research advantage are not claimed. A strong direct linear algebra method ties when supplied the same sparse witness. The transferable result is choosing a finite support and using exact arithmetic to synthesize a distinguishing matrix, then chaining the real theorem to exclude extra roots in the imaginary extension.

## Reproduction
For each sparse P={exponent: coefficient}, derivative d at a symbolic z with z^k=q is zero iff the vector indexed by residues r mod k of sum of c_e (e)_d q^floor((e-d)/k) over e>=d with e-d=r mod k is zero. Use exact rational arithmetic; at 1 use k=1,q=1. For positive/negative actual examples, these symbolic identities are sufficient in the displayed irreducible quotient or for the declared degree of z; q=1 imaginary quotient x²+1. Every asserted vanishing follows independently algebraically, not statistical evidence.
