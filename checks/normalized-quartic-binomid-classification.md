# A complete normalized quartic binomid classification

Claim: exactly 24 degree-four normalized binomid polynomials with no positive-integer zero, of which 16 have positive and 8 have signed values. This extends the degree-three classification in [S. Voloshyn, Polynomial Binomid Sequences, v1](https://arxiv.org/html/2612.32680v1), using its Theorem 1.1 and Proposition 1.2, and is not a new proof of those prerequisites. Historical priority and peer review are unconfirmed.

Let T(1)=1 and d_n=product(T(j), j=1..n), d_0=1. Binomid means d_(i+j)/(d_i d_j) is integral for all nonnegative i,j.

## Exact list
Each row gives three primitive factors ax+b and D, with T(x)=x times their product divided by D.
| (a,b) triples | D |
|---|---:|
| (1,0), (1,0), (1,0) | 1 |
| (1,0), (1,0), (1,1) | 2 |
| (1,0), (1,0), (2,-3) | -1 |
| (1,0), (1,0), (2,-1) | 1 |
| (1,0), (1,1), (1,1) | 4 |
| (1,0), (1,1), (1,2) | 6 |
| (1,0), (1,1), (2,-5) | -6 |
| (1,0), (1,1), (2,-3) | -2 |
| (1,0), (1,1), (2,-1) | 2 |
| (1,0), (1,1), (2,1) | 6 |
| (1,0), (1,2), (2,-1) | 3 |
| (1,0), (2,-5), (2,-1) | -3 |
| (1,0), (2,-3), (2,-3) | 1 |
| (1,0), (2,-3), (2,-1) | -1 |
| (1,0), (2,-1), (2,-1) | 1 |
| (1,0), (2,-1), (2,1) | 3 |
| (1,0), (3,-5), (3,-4) | 2 |
| (1,0), (3,-4), (3,-2) | -1 |
| (1,0), (3,-2), (3,-1) | 2 |
| (1,1), (1,2), (1,3) | 24 |
| (2,-3), (4,-7), (4,-5) | -3 |
| (2,-3), (4,-5), (4,-3) | 1 |
| (2,-1), (4,-5), (4,-3) | -1 |
| (2,-1), (4,-3), (4,-1) | 3 |

## Necessity: finite exact algorithm
The cited theorem provides a compulsory x factor, slopes 1..4, primitive factors, normalization divisor of 24 and b<=0 if a=4. Proposition 1.2 forces slope multiset (1,2,4,4) whenever slope 4 occurs. Generate all c=a+b among nonzero signed divisors of 24; retain gcd(a,c)=1, b=c-a, discard positive-integer roots and impose the slope-four intercept bound. There are 24 factor types. Select every unordered multiset of three with repetition and prepend x. Of 2600 candidates, 1134 pass D|24, 596 pass slope restriction, 174 pass T(2)..T(5) integral. Compute P(x)=x times three factors, F_0=1, F_n=F_(n-1)P(n) for n<=22. Reject if F_(i+j) is not divisible by F_i F_j for some i+j<=22. Exactly the 24 displayed remain. Scaling cancels in ratios, so this is exact signed-integer arithmetic. D>0 rows are positive at n=1,2,3 and all factors are positive for n>=4; D<0 rows eventually negative.

## Sufficiency: all prime powers
For a prime p and modulus M=p^k, keep factors with slope coprime to p. Count hits in 1..n with multiplicity, H_M(n). The valuation of each generalized binomial coefficient equals the sum over p-powers of H_M(i+j)-H_M(i)-H_M(j). Thus it suffices to prove every individual defect nonnegative. Let sorted hits in one period be h_1,...,h_d (the last is M because of x), extended by h_(j+d)=h_j+M; superadditivity is equivalent to h_(i+j)<=h_i+h_j for 1<=i,j<d. Indeed the number of hits is determined by the greatest index whose hit is at most n. These inequalities imply the count inequality, and conversely test at hit positions.

Use three active sets: p=2, p=3, and p>3. In each set let A be lcm of active slopes, C=max over active factors of |b|A/a, B=max(1, largest active slope, 3C). For M>B and coprime to A, the hit associated to each factor is (kM-b)/a for the unique appropriate k in 1..a. Its slope is determined by the unit residue M mod A. After multiplying comparisons by A, hit-order comparisons and sums are affine integer functions in M with constant bounded by 3C. Their signs therefore cannot change beyond B within a residue class. Hence test small powers of 2/3 actually belonging to the active set, every 2<=M<=B coprime to A for the other set (a safe overcoverage), and one representative B<M<=B+A for each unit residue in each set. Directly count hits and check all ordered residue pairs 0<=i,j<M. This is sufficient also outside the tested values by periodicity and the affine sign argument. For all 24 rows the finite test gives 246 moduli and 20,401 pairs, zero negative defects; largest modulus 25. The independent enumeration and direct-count test reproduced these counts. No all-degree claim is made.
